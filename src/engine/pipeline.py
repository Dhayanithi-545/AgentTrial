"""The scan pipeline as a LangGraph graph.

    inspect -> build_tasks -> check_tasks -> run_before -> fix -> run_after -> report
       |                          |                         |
       +-- no safe tools: stop    +-- no good tasks: stop   +-- nothing to fix: skip to report

LangGraph words: a node is one step (an async function). The state is one shared dict:
each node reads it and returns only the keys it changed. Edges say which node runs next.
The open server connection, the AI client and the progress function are not state:
they are passed in once when the graph is built.
"""

import asyncio
from datetime import datetime
from pathlib import Path
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from .connect import connect, is_remote, list_target_tools, safe_url
from .fixer import propose_fixes
from .instant_check import instant_check
from .llm import LLM
from .metrics import compare, split_summary
from .report import save_scan
from .runner import run_all
from .safety import allowed_tools, classify_tool
from .settings import RESULTS_DIR
from .task_builder import explore, write_tasks
from .task_check import check_tasks


class ScanState(TypedDict, total=False):
    # inputs
    target: str
    models: list[str]
    trials: int
    confirmed: list[str]       # unsure tools the user said are safe
    allow_write: bool
    tasks: list[dict]          # hand-written tasks; empty = Task Builder writes them
    task_count: int
    builder_model: str
    fixer_model: str | None    # None = no fixer
    tasks_only: bool           # stop after checking tasks (for review)
    # out_dir (below) may also be an input: where to save the report (web app uses the scan id)
    # outputs
    all_tools: list[dict]
    tools: list[dict]
    auto_tasks: bool
    dropped: list[dict]
    samples: list[dict]
    before_runs: list[dict]
    fixes: dict
    after_runs: list[dict]
    stop_reason: str
    instant: dict              # Instant Check result
    out_dir: str


def build_graph(llm, client, emit):
    """emit(step, text) reports progress; the CLI prints it, the web app streams it."""
    remote_of = lambda state: is_remote(state["target"])  # noqa: E731

    async def inspect(state):
        all_tools = await list_target_tools(client)
        tools = allowed_tools(all_tools, state.get("confirmed", []), state.get("allow_write", False))
        labels = ", ".join(f"{t['name']} [{classify_tool(t)}]" for t in all_tools)
        emit("inspect", f"{len(all_tools)} tools: {labels}")
        emit("inspect", f"{len(tools)} cleared for calling")
        instant = instant_check(all_tools)
        emit("instant_check", f"Description quality: {instant['score']}/100, grade {instant['grade']}")
        update: dict[str, Any] = {"all_tools": all_tools, "tools": tools, "instant": instant}
        if not tools:
            update["stop_reason"] = "No tool is cleared for calling. Confirm safe tools (likely-read-only / unsure) first."
        return update

    async def build_tasks(state):
        if state.get("tasks"):
            return {"auto_tasks": False}
        model, tools = state["builder_model"], state["tools"]
        emit("build_tasks", f"Task Builder ({model}) is exploring the server...")
        samples = await explore(llm, model, client, tools, remote_of(state))
        good = sum(not s["is_error"] for s in samples)
        emit("build_tasks", f"{len(samples)} sample calls, {good} worked. Writing tasks...")
        tasks = await write_tasks(llm, model, tools, [s for s in samples if not s["is_error"]], state["task_count"])
        emit("build_tasks", f"{len(tasks)} draft tasks written")
        return {"tasks": tasks, "samples": samples, "auto_tasks": True}

    async def check(state):
        if not state.get("auto_tasks"):
            return {"dropped": []}
        emit("check_tasks", "Task Check is test-calling every task...")
        kept, dropped = await check_tasks(state["tasks"], state["tools"], client, remote_of(state))
        emit("check_tasks", f"{len(kept)} tasks kept, {len(dropped)} dropped")
        emit("tasks", kept)
        for d in dropped:
            emit("check_tasks", f"  dropped: {d['reason']} | {d['task'][:70]}")
        update: dict[str, Any] = {"tasks": kept, "dropped": dropped}
        if len(kept) < 3:
            update["stop_reason"] = f"Only {len(kept)} usable tasks: too few for a fair score."
        elif state.get("tasks_only"):
            update["stop_reason"] = "Tasks are ready for review (tasks only)."
        return update

    async def run_before(state):
        emit("run_before", f"{len(state['tasks'])} tasks x {len(state['models'])} models x {state['trials']} trials")
        runs = await run_all(llm, client, state["models"], state["tasks"], state["tools"], {}, state["trials"],
                             remote_of(state), progress=lambda run: emit("run", run))
        return {"before_runs": runs}

    async def fix(state):
        fixer = state.get("fixer_model")
        if not fixer:
            emit("fix", "Fixer skipped")
            return {"fixes": {}}
        tuning = {t["id"] for t in state["tasks"] if t["split"] == "tuning"}
        emit("fix", f"Fixer ({fixer}) is rewriting descriptions from tuning failures only...")
        fixes = await asyncio.to_thread(propose_fixes, llm, fixer, state["tools"], [r for r in state["before_runs"] if r["task_id"] in tuning],
                              state["tasks"])
        emit("fix", f"Rewrote: {', '.join(fixes) or 'nothing'}")
        return {"fixes": fixes}

    async def run_after(state):
        emit("run_after", "Re-running the same tasks with the fixes")
        runs = await run_all(llm, client, state["models"], state["tasks"], state["tools"], state["fixes"],
                             state["trials"], remote_of(state), progress=lambda run: emit("run", run))
        return {"after_runs": runs}

    async def report(state):
        out = Path(state["out_dir"]) if state.get("out_dir") else RESULTS_DIR / datetime.now().strftime("%Y%m%d-%H%M%S")
        save_scan(out, scan_info(state), state, summaries(state))
        emit("report", f"Report: {out / 'report.md'}")
        return {"out_dir": str(out)}

    graph = StateGraph(ScanState)
    for name, node in [("inspect", inspect), ("build_tasks", build_tasks), ("check_tasks", check),
                       ("run_before", run_before), ("fix", fix), ("run_after", run_after), ("report", report)]:
        graph.add_node(name, node)
    graph.add_edge(START, "inspect")
    graph.add_conditional_edges("inspect", lambda s: END if s.get("stop_reason") else "build_tasks")
    graph.add_edge("build_tasks", "check_tasks")
    graph.add_conditional_edges("check_tasks", lambda s: END if s.get("stop_reason") else "run_before")
    graph.add_edge("run_before", "fix")
    graph.add_conditional_edges("fix", lambda s: "run_after" if s.get("fixes") else "report")
    graph.add_edge("run_after", "report")
    graph.add_edge("report", END)
    return graph.compile()


def scan_info(state):
    tasks, tools, all_tools = state["tasks"], state["tools"], state["all_tools"]
    return {"target": safe_url(state["target"]), "date": datetime.now().strftime("%Y-%m-%d"),
            "models": state["models"], "tasks": len(tasks),
            "tuning": sum(t["split"] == "tuning" for t in tasks),
            "heldout": sum(t["split"] == "heldout" for t in tasks), "trials": state["trials"],
            "tools_tested": len(tools), "tools_total": len(all_tools),
            "skipped": [t["name"] for t in all_tools if t not in tools],
            "auto_tasks": state.get("auto_tasks", False), "dropped_tasks": len(state.get("dropped", []))}


def summaries(state):
    """Before/after scores and the paired held-out proof."""
    tasks, schemas = state["tasks"], {t["name"]: t["input_schema"] for t in state["tools"]}
    before = split_summary(state["before_runs"], tasks, schemas)
    after = proof = None
    if state.get("after_runs"):
        after = split_summary(state["after_runs"], tasks, schemas)
        proof = {}
        for split in ("tuning", "heldout"):
            chosen = {t["id"] for t in tasks if t["split"] == split}
            proof[split] = compare([r for r in state["before_runs"] if r["task_id"] in chosen],
                                   [r for r in state["after_runs"] if r["task_id"] in chosen])
    return {"before": before, "after": after, "proof": proof, "accepted": fix_is_better(proof)}


def fix_is_better(proof):
    """Recommend a fix only if held-out did not drop AND, over all tasks, it fixed more runs than it broke.

    Held-out alone is not enough: when it is already at 100% it cannot show harm.
    """
    if not proof:
        return False
    fixed = proof["tuning"]["fixed"] + proof["heldout"]["fixed"]
    broken = proof["tuning"]["broken"] + proof["heldout"]["broken"]
    return proof["heldout"]["after"] >= proof["heldout"]["before"] and fixed > broken


async def run_scan(inputs, headers=None, emit=lambda step, text: None, keys=None, auth=None):
    """Connect, run the whole graph, return (final state, llm). Raises ConnectError / SetupError early.
    keys: a visitor's own AI keys for this scan only ({"groq": "..."}); otherwise .env keys are used."""
    models = inputs["models"] + [m for m in (inputs.get("builder_model"), inputs.get("fixer_model")) if m]
    llm = LLM(keys=keys)
    llm.check(models)
    await asyncio.to_thread(llm.verify_models, models)
    async with connect(inputs["target"], headers, auth) as client:
        final = await build_graph(llm, client, emit).ainvoke(inputs)
    return final, llm
