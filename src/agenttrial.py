"""AgentTrial command line. The engine lives in src/engine/.

Commands:
  python src/agenttrial.py tools --target https://learn.microsoft.com/api/mcp     # what the agent sees + safety
  python src/agenttrial.py check --target https://learn.microsoft.com/api/mcp     # Instant Check: grade metadata, no AI
  python src/agenttrial.py auto --target https://learn.microsoft.com/api/mcp      # AI writes + checks tasks, then scans
  python src/agenttrial.py auto --target URL --tasks-only                         # only build tasks, for review
  python src/agenttrial.py scan --tasks data/tasks.json                           # hand-written tasks
  python src/agenttrial.py scan --models mock                                     # offline demo, no API key

Login for servers that need it (secrets come from environment variables, never the command line):
  --token-env GITHUB_TOKEN               sends "Authorization: Bearer <value of GITHUB_TOKEN>"
  --header-env X-API-Key=MY_KEY_VAR      sends "X-API-Key: <value of MY_KEY_VAR>"
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

from engine.instant_check import instant_check
from engine.connect import ConnectError, connect, is_remote, list_target_tools, safe_url
from engine.llm import BudgetExceeded, EnvError, QuotaExceeded, SetupError
from engine.benchmark import run_benchmark
from engine.pipeline import run_scan, summaries
from engine.report import score_line
from engine.safety import classify_tool
from engine.settings import DEFAULT_MODELS, DEFAULT_TARGET, ROOT, load_env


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


async def cmd_check(args):
    async with connect(args.target, login_headers(args)) as client:
        tools = await list_target_tools(client)
    result = instant_check(tools)
    print(f"Instant Check: {safe_url(args.target)}  |  score {result['score']}/100, grade {result['grade']}  "
          f"|  {len(tools)} tools, about {result['tokens']} tokens\n")
    for tool in result["tools"]:
        print(f"{tool['grade']}  {tool['score']:>3}  {tool['name']}")
        for f in tool["findings"]:
            print(f"         [{f['severity']}] {f['message']}  Fix: {f['fix']}")
    for pair in result["lookalikes"]:
        print(f"\nLook-alike tools: {' / '.join(pair['tools'])} (word overlap {pair['similarity']})")
    for note in result["notes"]:
        print(f"\nNote: {note}")


class Printer:
    """Prints pipeline progress. Runs show as one character: . pass, F fail, E env error."""

    def __init__(self):
        self.model = None

    def __call__(self, step, item):
        if step != "run":
            if self.model:
                print()
                self.model = None
            print(f"[{step}] {item}", flush=True)
            return
        if item["model"] != self.model:
            print(("\n" if self.model else "") + f"  {item['model']}: ", end="")
            self.model = item["model"]
        print("." if item["passed"] else ("E" if item["label"] == "ENV_ERROR" else "F"), end="", flush=True)


def scan_inputs(args, tasks):
    models = [m.strip() for m in args.models.split(",") if m.strip()]
    real = [m for m in models if not m.startswith("mock")]
    if args.allow_write and is_remote(args.target):
        raise SystemExit("--allow-write is only for local servers you own.")
    first_real = real[0] if real else None
    fixer = None if args.no_fix else (args.fixer_model or first_real)
    builder = None if tasks else (getattr(args, "builder_model", None) or first_real)
    return {"target": args.target, "models": models, "trials": args.trials, "confirmed": confirmed_names(args),
            "allow_write": args.allow_write, "tasks": tasks, "task_count": getattr(args, "count", 0),
            "builder_model": builder,
            "fixer_model": fixer, "tasks_only": getattr(args, "tasks_only", False)}


async def run_and_print(args, tasks):
    if args.allow_write:
        print("WARNING: write tools are enabled. Only do this on a server you own.\n")
    inputs = scan_inputs(args, tasks)
    if not tasks and not inputs["builder_model"]:
        raise SystemExit("Building tasks needs a real AI model (e.g. --models groq:openai/gpt-oss-120b).")
    print(f"Target: {safe_url(args.target)} | Models: {', '.join(inputs['models'])} | Trials: {args.trials}")
    final, llm = await run_scan(inputs, login_headers(args), Printer())
    if final.get("tasks") and getattr(args, "save_tasks", None):
        Path(args.save_tasks).write_text(json.dumps(final["tasks"], indent=1), encoding="utf-8")
        print(f"Saved {len(final['tasks'])} tasks to {args.save_tasks}")
    if final.get("stop_reason"):
        print(f"\nStopped: {final['stop_reason']}")
    if final.get("out_dir"):
        s = summaries(final)
        print(f"\nBefore: {score_line(s['before']['all'])}")
        if s["after"]:
            print(f"After:  {score_line(s['after']['all'])} | held-out {s['proof']['heldout']['before']} -> "
                  f"{s['proof']['heldout']['after']} | fix {'recommended' if s['accepted'] else 'NOT recommended'}")
    print(f"LLM calls: {llm.calls} | tokens: {llm.tokens}")


async def cmd_scan(args):
    await run_and_print(args, json.loads(Path(args.tasks).read_text(encoding="utf-8")))


async def cmd_auto(args):
    await run_and_print(args, [])


async def cmd_bench(args):
    """Auto-scan every reviewed target and write one anonymized summary table."""
    targets = json.loads(Path(args.targets).read_text(encoding="utf-8"))
    models = [m.strip() for m in args.models.split(",") if m.strip()]
    out, rows = await run_benchmark(targets, models, args.count, args.trials, Printer())
    print(f"\nBenchmark of {len(rows)} servers: {out / 'benchmark.md'}")


def add_target_options(parser):
    parser.add_argument("--target", default=DEFAULT_TARGET, help="server command or https URL")
    parser.add_argument("--token-env", help="env var holding a bearer token for the server")
    parser.add_argument("--header-env", action="append", help="Header-Name=ENV_VAR (repeatable)")
    parser.add_argument("--allow-tools", help="comma list of likely-read-only/unsure tools you confirm are safe")


def add_run_options(parser, trials):
    parser.add_argument("--models", default=DEFAULT_MODELS, help="comma list of provider:model, or mock")
    parser.add_argument("--trials", type=int, default=trials)
    parser.add_argument("--fixer-model", default=None)
    parser.add_argument("--no-fix", action="store_true")
    parser.add_argument("--allow-write", action="store_true", help="only for local servers you own")


def build_parser():
    parser = argparse.ArgumentParser(description="Test how well AI agents use an MCP server.")
    sub = parser.add_subparsers(dest="command", required=True)
    add_target_options(sub.add_parser("tools", help="show the tools exactly as the agent sees them"))
    add_target_options(sub.add_parser("check", help="Instant Check: grade tool metadata in seconds, no AI"))
    auto = sub.add_parser("auto", help="AI writes and checks tasks for any server, then scans")
    add_target_options(auto)
    add_run_options(auto, trials=2)
    auto.add_argument("--count", type=int, default=16, help="tasks to ask the Task Builder for")
    auto.add_argument("--builder-model", default=None, help="default: first real model")
    auto.add_argument("--tasks-only", action="store_true", help="stop after building tasks")
    auto.add_argument("--save-tasks", default=str(ROOT / "data" / "tasks_draft.json"))
    scan = sub.add_parser("scan", help="scan with hand-written tasks")
    add_target_options(scan)
    add_run_options(scan, trials=3)
    scan.add_argument("--tasks", default=str(ROOT / "data" / "tasks.json"))
    bench = sub.add_parser("bench", help="auto-scan every reviewed public target; anonymized summary")
    bench.add_argument("--targets", default=str(ROOT / "data" / "benchmark_targets.json"))
    bench.add_argument("--models", default=DEFAULT_MODELS)
    bench.add_argument("--count", type=int, default=8)
    bench.add_argument("--trials", type=int, default=1)
    return parser


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to an older encoding
    load_env()
    args = build_parser().parse_args()
    commands = {"tools": cmd_tools, "check": cmd_check, "auto": cmd_auto, "scan": cmd_scan, "bench": cmd_bench}
    try:
        asyncio.run(commands[args.command](args))
    except (ConnectError, SetupError, BudgetExceeded, EnvError, QuotaExceeded) as err:
        raise SystemExit(f"Stopped: {err}")


if __name__ == "__main__":
    main()
