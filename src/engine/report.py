"""Report: Markdown a founder can read in two minutes, plus the raw JSON files."""

import json


def pct(x):
    return f"{x * 100:.0f}%"


def score_line(s):
    return f"{s['passed']} of {s['judged']} ({pct(s['passed'] / (s['judged'] or 1))}, likely range {pct(s['range'][0])}–{pct(s['range'][1])})"


def verdict(accepted, proof):
    fixed = proof["tuning"]["fixed"] + proof["heldout"]["fixed"]
    broken = proof["tuning"]["broken"] + proof["heldout"]["broken"]
    if accepted:
        return f"fix recommended: it fixed {fixed} runs and broke {broken}, and the held-out score did not drop."
    if proof["heldout"]["after"] < proof["heldout"]["before"]:
        return "fix NOT recommended: the held-out score dropped. See proof below."
    return f"fix NOT recommended: it fixed {fixed} runs but broke {broken}, so there is no clear gain."


def write_report(path, info, tools, before, after, fixes, accepted, proof, instant=None):
    b_all = before["all"]
    lines = [f"# Agent Usability Report: {info['target']}", "",
             f"**Date:** {info['date']} | **Models:** {', '.join(info['models'])} | **Tasks:** {info['tasks']} "
             f"({info['tuning']} tuning, {info['heldout']} held-out) | **Trials per task:** {info['trials']} | "
             f"**Tools tested:** {info['tools_tested']} of {info['tools_total']}", "", "## Headline"]
    headline = f"Agents completed **{score_line(b_all)}** runs."
    if after:
        headline += f" With the suggested fixes: **{score_line(after['all'])}** on the same models."
        headline += f" On held-out tasks the fixer never saw: {proof['heldout']['before']} → {proof['heldout']['after']} of {proof['heldout']['pairs']}."
    lines += [headline, ""]
    if after:
        lines += ["**Verdict:** " + verdict(accepted, proof), ""]
    if info.get("auto_tasks"):
        lines += [f"> Tasks were written by the Task Builder AI and test-called by Task Check "
                  f"({info.get('dropped_tasks', 0)} bad task(s) dropped). No human reviewed them: read `tasks.json`.", ""]
    if "mock:" in " ".join(info["models"]):
        lines += ["> Note: `mock` is a keyword baseline, not an AI model. Use real models for client reports.", ""]
    if instant:
        lines += instant_lines(instant)
    lines += ["## What we tested", "",
              f"Skipped for safety (not clearly read-only): {', '.join(info['skipped']) or 'none'}.", "",
              "## Why runs failed", "", "| Label | Runs |", "|---|---|"]
    lines += [f"| {k} | {v} |" for k, v in sorted(b_all["labels"].items(), key=lambda x: -x[1])]
    lines += ["", "## Model matrix", "", "| Model | Before | Passed all trials | After |", "|---|---|---|---|"]
    for model, m in b_all["per_model"].items():
        a = after["all"]["per_model"].get(model) if after else None
        lines.append(f"| {model} | {m['passed']} of {m['judged']} | {pct(m['pass_all_trials'])} | "
                     f"{(str(a['passed']) + ' of ' + str(a['judged'])) if a else '-'} |")
    lines += ["", "## Where agents get confused", "", "| Expected tool | Agent called first | Times |", "|---|---|---|"]
    pairs = [(e, c, n) for e, row in b_all["confusion"].items() for c, n in row.items() if c != e]
    lines += [f"| {e} | {c} | {n} |" for e, c, n in sorted(pairs, key=lambda x: -x[2])] or ["| - | - | 0 |"]
    lines += ["", "## Per-tool choice (before)", "", "| Tool | Precision | Recall | Note |", "|---|---|---|---|"]
    for name, t in sorted(b_all["per_tool"].items()):
        lines.append(f"| {name} | {pct(t['precision'])} | {pct(t['recall'])} | {'few tasks, low confidence' if t['low_confidence'] else ''} |")
    a = b_all["args"]
    lines += ["", f"Arguments (calls to an expected tool: {a['calls']}): made-up argument names {pct(a['made_up_arg_rate'])}, "
              f"all expected given {pct(a['all_expected_given'])}, all required given {pct(a['all_required_given'])}, "
              f"exact values {pct(a['exact_values'])}.", ""]
    if fixes:
        lines += ["## Fix patch", ""]
        old = {t["name"]: t for t in tools}
        for name, fix in fixes.items():
            lines += [f"### {name}", f"- Current: \"{old[name]['description']}\"",
                      f"- Proposed: \"{fix.get('description', old[name]['description'])}\""]
            for param, text in fix.get("params", {}).items():
                lines.append(f"- Parameter `{param}`: \"{text}\"")
            lines += [f"- Why: {fix.get('why', '')}", ""]
    if after:
        lines += ["## Proof", "", "| Set | Before | After | Fixed | Broken | Avg steps (b/a) | Avg tokens (b/a) |",
                  "|---|---|---|---|---|---|---|"]
        for split in ("tuning", "heldout"):
            p, sb, sa = proof[split], before[split], after[split]
            lines.append(f"| {'Held-out' if split == 'heldout' else 'Tuning'} | {p['before']} of {p['pairs']} | "
                         f"{p['after']} of {p['pairs']} | {p['fixed']} | {p['broken']} | "
                         f"{sb['avg_steps']:.1f} / {sa['avg_steps']:.1f} | {sb['avg_tokens']:.0f} / {sa['avg_tokens']:.0f} |")
        lines.append("")
    lines += ["## Caveats", "",
              f"- {b_all['judged']} judged runs; small samples are indicative, not definitive.",
              f"- Runs left out because of rate limits or network errors: {b_all['env_errors']}.",
              f"- Tasks that passed in some trials but not others: {', '.join(b_all['flaky']) or 'none'}.",
              "- Server error messages cannot be changed by an override; rewrite them in the server code.", ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def save_scan(out, info, state, s):
    """Write report.md, results.json, tasks.json and patch.json (if there are fixes) into folder `out`."""
    out.mkdir(parents=True, exist_ok=True)
    raw = {"info": info, "tasks": state["tasks"], "dropped": state.get("dropped", []),
           "before": state["before_runs"], "after": state.get("after_runs", []),
           "fixes": state.get("fixes", {}), "accepted": s["accepted"], "instant": state.get("instant")}
    (out / "results.json").write_text(json.dumps(raw, indent=1), encoding="utf-8")
    (out / "tasks.json").write_text(json.dumps(state["tasks"], indent=1), encoding="utf-8")
    if state.get("fixes"):
        (out / "patch.json").write_text(json.dumps(state["fixes"], indent=1), encoding="utf-8")
    write_report(out / "report.md", info, state["tools"], s["before"], s["after"],
                 state.get("fixes", {}), s["accepted"], s["proof"], state.get("instant"))


def instant_lines(instant):
    """Report section for the Instant Check (rules only, no AI)."""
    lines = ["## Instant Check (description quality, no AI)", "",
             f"Score **{instant['score']}/100, grade {instant['grade']}**. Tool list size: about {instant['tokens']} tokens.", "",
             "| Tool | Grade | Main problems |", "|---|---|---|"]
    for tool in instant["tools"]:
        problems = "; ".join(f["message"] for f in tool["findings"][:3]) or "none"
        lines.append(f"| {tool['name']} | {tool['grade']} ({tool['score']}) | {problems} |")
    for pair in instant["lookalikes"]:
        lines.append(f"\nLook-alike tools: {' / '.join(pair['tools'])}.")
    return lines + [f"\n{note}" for note in instant["notes"]] + [""]
