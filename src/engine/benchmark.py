"""Benchmark: run the full auto scan on several public servers and write one summary.

Targets come from a reviewed file (data/benchmark_targets.json): each has a public label,
the URL and the exact unsure tools the builder approved. The summary uses labels only
("Server 2, docs search B"); real names go to a private mapping file next to it.
"""

import json
from datetime import datetime

from .connect import ConnectError
from .llm import BudgetExceeded, EnvError, QuotaExceeded, SetupError
from .pipeline import run_scan, summaries
from .report import pct
from .settings import RESULTS_DIR

STOPPERS = (ConnectError, SetupError, QuotaExceeded, EnvError, BudgetExceeded)


async def run_benchmark(targets, models, count, trials, emit):
    """Scan each target in turn. A failure on one target is recorded and the rest continue."""
    out = RESULTS_DIR / f"bench-{datetime.now():%Y%m%d-%H%M%S}"
    rows = []
    for n, target in enumerate(targets, start=1):
        name = f"Server {n}, {target['label']}"
        emit("bench", f"{name}: starting")
        inputs = {"target": target["url"], "models": models, "trials": trials, "confirmed": target.get("allow_tools", []),
                  "allow_write": False, "tasks": [], "task_count": count, "builder_model": models[0],
                  "fixer_model": models[0], "out_dir": str(out / f"server-{n}")}
        try:
            final, llm = await run_scan(inputs, None, emit)
            rows.append(row_for(name, final, llm))
        except STOPPERS as err:
            rows.append({"server": name, "error": str(err)})
            if isinstance(err, QuotaExceeded):
                emit("bench", "AI quota used up: stopping the benchmark here.")
                break
        emit("bench", f"{name}: {rows[-1].get('error') or rows[-1]['before']}")
    write_summary(out, targets, rows, models, count, trials)
    return out, rows


def row_for(name, final, llm):
    if not final.get("before_runs"):
        return {"server": name, "error": final.get("stop_reason") or "no runs"}
    s = summaries(final)
    b = s["before"]["all"]
    labels = sorted(b["labels"].items(), key=lambda kv: -kv[1])
    row = {"server": name, "tools": len(final["tools"]), "grade": final["instant"]["grade"],
           "tasks": len(final["tasks"]), "dropped": len(final.get("dropped", [])),
           "before": f"{b['passed']} of {b['judged']} ({pct(b['passed'] / (b['judged'] or 1))})",
           "top_failure": labels[0][0] if labels else "none", "llm_calls": llm.calls}
    if s["after"]:
        a, p = s["after"]["all"], s["proof"]
        row["after"] = f"{a['passed']} of {a['judged']} ({pct(a['passed'] / (a['judged'] or 1))})"
        row["fix"] = "recommended" if s["accepted"] else "not recommended"
        row["fixed_broken"] = f"{p['tuning']['fixed'] + p['heldout']['fixed']} / {p['tuning']['broken'] + p['heldout']['broken']}"
    return row


def write_summary(out, targets, rows, models, count, trials):
    out.mkdir(parents=True, exist_ok=True)
    (out / "benchmark.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    private = {f"Server {n}": t["url"] for n, t in enumerate(targets, start=1)}
    (out / "PRIVATE-server-names.json").write_text(json.dumps(private, indent=1), encoding="utf-8")
    lines = [f"# MCP agent-usability benchmark ({datetime.now():%Y-%m-%d})", "",
             f"Models: {', '.join(models)}. Up to {count} AI-written tasks per server, {trials} trial(s) each. "
             "Only read-only tools were called. Server names are anonymized.", "",
             "| Server | Tools | Description grade | Tasks (dropped) | Before | After fix | Fixed / broken | Fix | Top failure |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if "error" in r:
            lines.append(f"| {r['server']} | - | - | - | not scanned: {r['error'][:80]} | - | - | - | - |")
        else:
            lines.append(f"| {r['server']} | {r['tools']} | {r['grade']} | {r['tasks']} ({r['dropped']}) | {r['before']} | "
                         f"{r.get('after', '-')} | {r.get('fixed_broken', '-')} | {r.get('fix', '-')} | {r['top_failure']} |")
    lines += ["", "Small samples: read these as signals, not rankings. Each server folder holds its full report."]
    (out / "benchmark.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
