"""AgentTrial command line. The engine lives in src/engine/.

Commands:
  python src/agenttrial.py tools --target https://mcp.deepwiki.com/mcp
  python src/agenttrial.py scan --models mock                       # offline demo, no API key
  python src/agenttrial.py scan --models groq:openai/gpt-oss-120b
  python src/agenttrial.py draft-tasks --model groq:openai/gpt-oss-120b --target URL

Login for servers that need it (secrets come from environment variables, never the command line):
  --token-env GITHUB_TOKEN               sends "Authorization: Bearer <value of GITHUB_TOKEN>"
  --header-env X-API-Key=MY_KEY_VAR      sends "X-API-Key: <value of MY_KEY_VAR>"
"""

import argparse
import asyncio
import json
import os
import sys
from datetime import datetime
from pathlib import Path

from engine.connect import ConnectError, call_target, connect, is_remote, list_target_tools, safe_url
from engine.fixer import draft_tasks, propose_fixes
from engine.llm import LLM, BudgetExceeded, EnvError, SetupError
from engine.metrics import compare, split_summary
from engine.report import score_line, write_report
from engine.runner import run_all
from engine.safety import allowed_tools, classify_tool
from engine.settings import DEFAULT_MODELS, DEFAULT_TARGET, RESULTS_DIR, ROOT, load_env


def login_headers(args):
    """Build login headers from environment variables named on the command line."""
    headers = {}
    if args.token_env:
        headers["Authorization"] = f"Bearer {read_secret(args.token_env)}"
    for pair in args.header_env or []:
        name, _, var = pair.partition("=")
        if not name or not var:
            raise SystemExit(f"--header-env must look like Header-Name=ENV_VAR, got: {pair}")
        headers[name.strip()] = read_secret(var.strip())
    if headers and not is_remote(args.target):
        raise SystemExit("Login headers only work with a URL target. Local servers read secrets from their own env.")
    return headers


def read_secret(var):
    value = os.environ.get(var)
    if not value:
        raise SystemExit(f"Environment variable {var} is empty. Put it in .env or set it in your shell.")
    return value


def confirmed_names(args):
    return [n.strip() for n in (args.allow_tools or "").split(",") if n.strip()]


async def cmd_tools(args):
    async with connect(args.target, login_headers(args)) as client:
        tools = await list_target_tools(client)
    print(f"{len(tools)} tools on {safe_url(args.target)}\n")
    for t in tools:
        print(f"[{classify_tool(t)}] {t['name']}")
        print(f"    description: {t['description'][:300]!r}")
        print(f"    inputs: {json.dumps(t['input_schema'].get('properties', {}))[:300]}\n")
    unsure = [t["name"] for t in tools if classify_tool(t) in ("likely-read-only", "unsure")]
    if unsure:
        print(f"Not called unless you confirm with --allow-tools: {','.join(unsure)}")


async def cmd_draft_tasks(args):
    """Collect sample data with argument-free safe calls, then ask a model for draft tasks."""
    LLM.check([args.model])
    llm = LLM()
    llm.verify_models([args.model])
    remote = is_remote(args.target)
    async with connect(args.target, login_headers(args)) as client:
        tools = allowed_tools(await list_target_tools(client), confirmed_names(args))
        samples = {}
        for t in tools:  # only tools that need no arguments, so we never guess inputs
            if not t["input_schema"].get("required"):
                _, samples[t["name"]] = await call_target(client, t["name"], {}, {t["name"]}, remote)
    tasks = draft_tasks(llm, args.model, tools, {k: v[:800] for k, v in samples.items()}, args.count)
    Path(args.out).write_text(json.dumps(tasks, indent=1), encoding="utf-8")
    print(f"Wrote {len(tasks)} draft tasks to {args.out}. Review every task by hand before using it.")


async def cmd_scan(args):
    models = [m.strip() for m in args.models.split(",") if m.strip()]
    tasks = json.loads(Path(args.tasks).read_text(encoding="utf-8"))
    LLM.check(models + ([args.fixer_model] if args.fixer_model else []))
    remote = is_remote(args.target)
    if args.allow_write:
        if remote:
            raise SystemExit("--allow-write is only for local servers you own.")
        print("WARNING: write tools are enabled. Only do this on a server you own.\n")
    llm = LLM()
    llm.verify_models(models + ([args.fixer_model] if args.fixer_model else []))
    async with connect(args.target, login_headers(args)) as client:
        all_tools = await list_target_tools(client)
        tools = allowed_tools(all_tools, confirmed_names(args), args.allow_write)
        if not tools:
            raise SystemExit("No tool is cleared for calling. Run the 'tools' command and confirm safe ones with --allow-tools.")
        schemas = {t["name"]: t["input_schema"] for t in tools}
        skipped = [t["name"] for t in all_tools if t not in tools]
        print(f"Target: {safe_url(args.target)} | {len(tools)} tools allowed, skipped: {', '.join(skipped) or 'none'}")
        print(f"Tasks: {len(tasks)} | Models: {', '.join(models)} | Trials: {args.trials}\n\nBefore:")
        before_runs = await run_all(llm, client, models, tasks, tools, {}, args.trials, remote)
        before = split_summary(before_runs, tasks, schemas)

        fixes, after_runs, after, proof, accepted = {}, [], None, None, False
        fixer = args.fixer_model or next((m for m in models if not m.startswith("mock")), None)
        if args.no_fix:
            print("\nFixer skipped (--no-fix).")
        elif not fixer:
            print("\nFixer skipped: it needs a real AI model (use --fixer-model provider:model).")
        else:
            tuning_ids = {t["id"] for t in tasks if t["split"] == "tuning"}
            print(f"\nFixer ({fixer}) is rewriting metadata from tuning failures only...")
            fixes = propose_fixes(llm, fixer, tools, [r for r in before_runs if r["task_id"] in tuning_ids], tasks)
            if fixes:
                print(f"Rewrote: {', '.join(fixes)}\n\nAfter:")
                after_runs = await run_all(llm, client, models, tasks, tools, fixes, args.trials, remote)
                after = split_summary(after_runs, tasks, schemas)
                proof = {}
                for split in ("tuning", "heldout"):
                    chosen = {t["id"] for t in tasks if t["split"] == split}
                    proof[split] = compare([r for r in before_runs if r["task_id"] in chosen],
                                           [r for r in after_runs if r["task_id"] in chosen])
                accepted = proof["heldout"]["after"] >= proof["heldout"]["before"]
            else:
                print("Fixer found nothing to change.")

    out = RESULTS_DIR / datetime.now().strftime("%Y%m%d-%H%M%S")
    out.mkdir(parents=True)
    info = {"target": safe_url(args.target), "date": datetime.now().strftime("%Y-%m-%d"), "models": models,
            "tasks": len(tasks), "tuning": sum(t["split"] == "tuning" for t in tasks),
            "heldout": sum(t["split"] == "heldout" for t in tasks), "trials": args.trials,
            "tools_tested": len(tools), "tools_total": len(all_tools), "skipped": skipped}
    (out / "results.json").write_text(json.dumps({"info": info, "before": before_runs, "after": after_runs,
                                                  "fixes": fixes, "accepted": accepted}, indent=1), encoding="utf-8")
    if fixes:
        (out / "patch.json").write_text(json.dumps(fixes, indent=1), encoding="utf-8")
    write_report(out / "report.md", info, tools, before, after, fixes, accepted, proof)
    print(f"\nBefore: {score_line(before['all'])}")
    if after:
        print(f"After:  {score_line(after['all'])} | held-out {proof['heldout']['before']} -> "
              f"{proof['heldout']['after']} | fix {'accepted' if accepted else 'NOT recommended'}")
    print(f"LLM calls: {llm.calls} | tokens: {llm.tokens}\nReport: {out / 'report.md'}")


def add_target_options(parser):
    parser.add_argument("--target", default=DEFAULT_TARGET, help="server command or https URL")
    parser.add_argument("--token-env", help="env var holding a bearer token for the server")
    parser.add_argument("--header-env", action="append", help="Header-Name=ENV_VAR (repeatable)")
    parser.add_argument("--allow-tools", help="comma list of likely-read-only/unsure tools you confirm are safe")


def build_parser():
    parser = argparse.ArgumentParser(description="Test how well AI agents use an MCP server.")
    sub = parser.add_subparsers(dest="command", required=True)
    add_target_options(sub.add_parser("tools", help="show the tools exactly as the agent sees them"))
    draft = sub.add_parser("draft-tasks", help="ask a model to draft tasks for a new target (review them!)")
    add_target_options(draft)
    draft.add_argument("--model", required=True, help="provider:model")
    draft.add_argument("--count", type=int, default=24)
    draft.add_argument("--out", default=str(ROOT / "data" / "tasks_draft.json"))
    scan = sub.add_parser("scan", help="run tasks, judge, fix, re-run, write a report")
    add_target_options(scan)
    scan.add_argument("--tasks", default=str(ROOT / "data" / "tasks.json"))
    scan.add_argument("--models", default=DEFAULT_MODELS, help="comma list of provider:model, or mock")
    scan.add_argument("--trials", type=int, default=3)
    scan.add_argument("--fixer-model", default=None)
    scan.add_argument("--no-fix", action="store_true")
    scan.add_argument("--allow-write", action="store_true", help="only for local servers you own")
    return parser


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to an older encoding
    load_env()
    args = build_parser().parse_args()
    commands = {"tools": cmd_tools, "draft-tasks": cmd_draft_tasks, "scan": cmd_scan}
    try:
        asyncio.run(commands[args.command](args))
    except (ConnectError, SetupError, BudgetExceeded, EnvError) as err:
        raise SystemExit(f"Stopped: {err}")


if __name__ == "__main__":
    main()
