import { useState } from "react";
import { pct, shortModel as short, type Run, type Summary, type View } from "./api";
import TracePanel, { LABELS } from "./TracePanel";

const score = (s: Summary) => `${s.passed} of ${s.judged}`;
const range = (s: Summary) => `likely ${Math.round(s.range[0] * 100)} to ${Math.round(s.range[1] * 100)}%`;

export default function Report({ view, onNew }: { view: View; onNew: () => void }) {
  const [copied, setCopied] = useState(false);
  const host = new URL(view.target).host;
  const s = view.scores;
  const firstFailed = view.runs.find((r) => !r.passed)?.task_id ?? view.tasks[0]?.id;
  const [taskId, setTaskId] = useState<string | undefined>(firstFailed);
  const [runIndex, setRunIndex] = useState(0);
  const taskRuns = view.runs.filter((r) => r.task_id === taskId);
  const pick = (id: string) => {
    setTaskId(id);
    const runs = view.runs.filter((r) => r.task_id === id);
    setRunIndex(Math.max(0, runs.findIndex((r) => !r.passed)));
    // On narrow screens the trace sits below the list: bring it into view.
    if (window.matchMedia("(max-width: 70rem)").matches) {
      const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      requestAnimationFrame(() => document.querySelector(".trace")?.scrollIntoView({ behavior: still ? "auto" : "smooth" }));
    }
  };

  async function copyLink() {
    try {
      await navigator.clipboard.writeText(window.location.href);
      setCopied(true);
    } catch {
      setCopied(false);
    }
  }

  return (
    <article className="report" aria-labelledby="report-title">
      <header className="report__head">
        <h1 id="report-title">Report for {host}</h1>
        <div className="report__actions">
          <a className="btn btn--quiet btn--small" href={`/api/scans/${view.id}/report.md`} download>Download report</a>
          <button type="button" className="btn btn--quiet btn--small" onClick={copyLink}>{copied ? "Link copied" : "Copy link"}</button>
          <button type="button" className="btn btn--quiet btn--small" onClick={onNew}>Check another server</button>
        </div>
      </header>

      {!s ? (
        <p className="alert" role="status">The scan stopped before agents ran: {view.stop_reason ?? "no reason given"}.</p>
      ) : <Headline view={view} />}
      <div className="with-trace">
        <div className="with-trace__main">
          {s ? (
            <>
              <Tasks view={view} selected={taskId} onPick={pick} />
              <Failures before={s.before.all} />
              <Models view={view} />
              <Fixes view={view} />
            </>
          ) : null}
          <Grades view={view} />
          <Caveats view={view} />
        </div>
        {s ? (
          <TracePanel task={view.tasks.find((t) => t.id === taskId)} runs={taskRuns}
            selected={runIndex} onSelect={setRunIndex} />
        ) : null}
      </div>
    </article>
  );
}

// Same rule as engine/pipeline.py fix_is_better(), applied here too so older saved reports read the same way.
function fixHelps(proof: NonNullable<View["scores"]>["proof"]) {
  if (!proof) return false;
  const fixed = proof.tuning.fixed + proof.heldout.fixed;
  const broken = proof.tuning.broken + proof.heldout.broken;
  return proof.heldout.after >= proof.heldout.before && fixed > broken;
}

function Headline({ view }: { view: View }) {
  const s = view.scores!;
  const b = s.before.all;
  const proof = s.proof;
  const helps = fixHelps(proof);
  return (
    <section className="figures" aria-label="Headline results">
      <div className="plate">
        <span className="plate__label">Agents succeeded</span>
        <span className="plate__figure">{pct(b.passed, b.judged)}%</span>
        <span className="plate__unit">{score(b)} runs, {range(b)}</span>
      </div>
      {s.after ? (
        <div className="plate">
          <span className="plate__label">With our fixes</span>
          <span className="plate__figure">{pct(s.after.all.passed, s.after.all.judged)}%</span>
          <span className="plate__unit">{score(s.after.all)} runs</span>
        </div>
      ) : null}
      {proof ? (
        <div className="plate">
          <span className="plate__label">Tasks the fixer never saw</span>
          <span className="plate__figure">{proof.heldout.before} to {proof.heldout.after}</span>
          <span className="plate__unit">of {proof.heldout.pairs} runs passed</span>
        </div>
      ) : null}
      <p className={helps ? "verdict verdict--yes" : "verdict"}>
        {!s.after || !proof ? "No fix was needed or proposed."
          : helps ? `The fix helps (fixed ${proof.tuning.fixed + proof.heldout.fixed} runs, broke ${proof.tuning.broken + proof.heldout.broken}): apply the new descriptions below.`
          : `The fix did not clearly help (fixed ${proof.tuning.fixed + proof.heldout.fixed} runs, broke ${proof.tuning.broken + proof.heldout.broken}). Treat the rewrites below as ideas, not a patch.`}
      </p>
    </section>
  );
}

function Models({ view }: { view: View }) {
  const s = view.scores!;
  return (
    <section aria-labelledby="models-title">
      <h2 id="models-title">By model</h2>
      <div className="table-wrap">
        <table>
          <thead><tr><th scope="col">Model</th><th scope="col" className="num">Before</th><th scope="col" className="num">After fix</th>
            <th scope="col" className="num">Passed every try</th></tr></thead>
          <tbody>
            {Object.entries(s.before.all.per_model).map(([model, m]) => {
              const a = s.after?.all.per_model[model];
              return (
                <tr key={model}>
                  <th scope="row">{short(model)}</th>
                  <td className="num">{m.passed} of {m.judged}</td>
                  <td className="num">{a ? `${a.passed} of ${a.judged}` : "not run"}</td>
                  <td className="num">{Math.round(m.pass_all_trials * 100)}%</td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </section>
  );
}

function Failures({ before }: { before: Summary }) {
  const labels = Object.entries(before.labels).sort((a, b) => b[1] - a[1]);
  const confused = Object.entries(before.confusion).flatMap(([expected, row]) =>
    Object.entries(row).filter(([called]) => called !== expected).map(([called, n]) => ({ expected, called, n })));
  if (!labels.length) return <section><h2>Why runs failed</h2><p>No run failed.</p></section>;
  return (
    <section aria-labelledby="fail-title">
      <h2 id="fail-title">Why runs failed</h2>
      <div className="table-wrap">
        <table>
          <thead><tr><th scope="col">What went wrong</th><th scope="col" className="num">Runs</th></tr></thead>
          <tbody>{labels.map(([label, n]) => (
            <tr key={label}><th scope="row">{LABELS[label] ?? label}</th><td className="num">{n}</td></tr>
          ))}</tbody>
        </table>
      </div>
      {confused.length ? (
        <ul className="notes">
          {confused.sort((a, b) => b.n - a.n).map((c) => (
            <li key={c.expected + c.called}>
              {c.expected === "(none)" ? "Should have called no tool" : <>Needed <code>{c.expected}</code></>}
              {c.called === "(none)" ? ", called nothing" : <>, called <code>{c.called}</code> first</>}
              {" "}({c.n} {c.n === 1 ? "time" : "times"}).
            </li>
          ))}
        </ul>
      ) : null}
    </section>
  );
}

function Fixes({ view }: { view: View }) {
  const entries = Object.entries(view.fixes);
  if (!entries.length) return null;
  const current = Object.fromEntries(view.tools.map((t) => [t.name, t.description]));
  return (
    <section aria-labelledby="fix-title">
      <h2 id="fix-title">Suggested descriptions</h2>
      <dl className="fixes">
        {entries.map(([name, fix]) => (
          <div className="fix" key={name}>
            <dt><code>{name}</code></dt>
            <dd>
              <p className="fix__old"><span className="muted">Now:</span> {current[name] || "(empty)"}</p>
              <p className="fix__new"><span className="muted">Suggested:</span> {fix.description ?? current[name]}</p>
              {Object.entries(fix.params ?? {}).map(([param, text]) => (
                <p key={param}><span className="muted">Input {param}:</span> {text}</p>
              ))}
              {fix.why ? <p className="muted">Why: {fix.why}</p> : null}
            </dd>
          </div>
        ))}
      </dl>
    </section>
  );
}

function outcome(runs: Run[]) {
  if (!runs.length) return "";
  const passed = runs.filter((r) => r.passed).length;
  if (passed === runs.length) return "Pass";
  const label = runs.find((r) => !r.passed)?.label;
  return passed ? `${passed}/${runs.length}` : `Fail: ${LABELS[label ?? ""] ?? label ?? "unknown"}`;
}

function Tasks({ view, selected, onPick }: { view: View; selected?: string; onPick: (id: string) => void }) {
  return (
    <section aria-labelledby="tasks-title">
      <h2 id="tasks-title">Every task</h2>
      <p className="muted">Written by AI from your tools and checked by calling them. Pick one to trace it.</p>
      <ul className="tasklist">
        {view.tasks.map((task) => {
          const mine = view.runs.filter((r) => r.task_id === task.id);
          const failed = mine.some((r) => !r.passed);
          return (
            <li key={task.id}>
              <button type="button" className={failed ? "taskrow taskrow--fail" : "taskrow"} aria-pressed={task.id === selected}
                onClick={() => onPick(task.id)}>
                <span className="taskrow__text">{task.task}</span>
                <span className="taskrow__meta">
                  <code>{task.expected.join(" then ") || "no tool"}</code>
                  {task.split === "heldout" ? <span className="tag">held-out</span> : null}
                </span>
                <span className="taskrow__results">
                  {view.models.map((m) => {
                    const before = outcome(mine.filter((r) => r.model === m && r.phase === "before"));
                    const after = outcome(mine.filter((r) => r.model === m && r.phase === "after"));
                    return (
                      <span key={m}>{short(m)}: {before}{after && after !== before ? `, then ${after}` : ""}</span>
                    );
                  })}
                </span>
              </button>
            </li>
          );
        })}
      </ul>
    </section>
  );
}

function Grades({ view }: { view: View }) {
  if (!view.instant) return null;
  return (
    <section aria-labelledby="grade-title">
      <h2 id="grade-title">Description grade: {view.instant.grade} ({view.instant.score}/100)</h2>
      <div className="table-wrap">
        <table>
          <thead><tr><th scope="col">Tool</th><th scope="col" className="num">Grade</th><th scope="col">What to improve</th></tr></thead>
          <tbody>{view.instant.tools.map((t) => (
            <tr key={t.name}>
              <th scope="row" className="tool-name">{t.name}</th>
              <td className="num">{t.grade} {t.score}</td>
              <td className="problem">{t.findings.map((f) => f.fix).slice(0, 2).join(" ") || "Nothing found"}</td>
            </tr>
          ))}</tbody>
        </table>
      </div>
    </section>
  );
}

function Caveats({ view }: { view: View }) {
  const s = view.scores;
  return (
    <section aria-labelledby="caveat-title" className="caveats">
      <h2 id="caveat-title">Read this with care</h2>
      <ul>
        <li>{view.tasks.length} AI-written tasks, {view.trials} {view.trials === 1 ? "try" : "tries"} each: a quick signal, not a benchmark.</li>
        {view.dropped.length ? <li>{view.dropped.length} weak {view.dropped.length === 1 ? "task was" : "tasks were"} dropped before running.</li> : null}
        {s && s.before.all.env_errors ? <li>{s.before.all.env_errors} runs hit network or rate limits and are not counted.</li> : null}
        <li>Only read-only tools were called. Tested {view.tested_tools.length} of {view.tools.length} tools.</li>
        <li>{view.llm.calls} AI calls, {view.llm.tokens.toLocaleString("en")} tokens.</li>
      </ul>
    </section>
  );
}
