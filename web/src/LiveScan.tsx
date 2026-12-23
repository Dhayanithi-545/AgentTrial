import { useEffect, useRef, useState } from "react";
import { shortModel, watchScan, type Run, type ScanEvent, type Task } from "./api";
import RouteMap, { type Lit } from "./RouteMap";
import TracePanel from "./TracePanel";

// Pipeline steps in order, keyed by the step names the backend emits.
const STEPS: { key: string; label: string }[] = [
  { key: "inspect", label: "Read tools" },
  { key: "build_tasks", label: "Write tasks" },
  { key: "check_tasks", label: "Check tasks" },
  { key: "run_before", label: "Run" },
  { key: "fix", label: "Fix" },
  { key: "run_after", label: "Re-run" },
  { key: "report", label: "Report" },
];
const TEXT_STEPS = new Set([...STEPS.map((s) => s.key), "instant_check"]);

type LiveRun = Run & { phase: "before" | "after" };

export default function LiveScan({ id, onDone, onNew }: { id: string; onDone: () => void; onNew: () => void }) {
  const [current, setCurrent] = useState("queued");
  const [lines, setLines] = useState<string[]>([]);
  const [runs, setRuns] = useState<LiveRun[]>([]);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [tools, setTools] = useState<string[]>([]);
  const [picked, setPicked] = useState<number | null>(null); // null = follow the newest run
  const [ended, setEnded] = useState(false);
  const done = useRef(onDone);
  done.current = onDone;

  useEffect(() => {
    let phase: "before" | "after" = "before";
    const stop = watchScan(id, (event: ScanEvent) => {
      if (event.step === "run") {
        const run = event.data as Run;
        setRuns((now) => [...now, { ...run, phase }]);
        return;
      }
      if (event.step === "tasks") { setTasks(event.data as Task[]); return; }
      const text = String(event.data);
      if (event.step === "inspect" && text.includes(" tools: ")) {
        setTools(text.split(" tools: ")[1].split(", ").map((t) => t.replace(/ \[.*\]$/, "")));
      }
      if (event.step === "run_after") phase = "after";
      if (STEPS.some((s) => s.key === event.step)) setCurrent(event.step);
      if (TEXT_STEPS.has(event.step)) setLines((now) => [...now.slice(-4), text]);
    }, () => { setEnded(true); done.current(); });
    return stop;
  }, [id]);

  const reached = STEPS.findIndex((s) => s.key === current);
  const models = [...new Set(runs.map((r) => r.model))];
  const shownIndex = picked ?? runs.length - 1;
  const shown = runs[shownIndex];
  const lastCalled = runs.length ? runs[runs.length - 1].calls.at(-1)?.tool ?? null : null;
  const lit: Lit = {};
  for (const r of runs) for (const c of r.calls) lit[c.tool] = r.passed ? "pass" : "fail";

  return (
    <section className="live" aria-labelledby="live-title">
      <div className="live__head">
        <div>
          <h1 id="live-title">{ended ? "Scan finished" : "Scan running"}</h1>
          <p className="muted">You can leave: the link in your address bar opens the report when it is ready.</p>
        </div>
        <button type="button" className="btn btn--quiet btn--small" onClick={onNew}>Check another server</button>
      </div>

      <ol className="steps" aria-label="Scan steps">
        {STEPS.map((step, i) => (
          <li key={step.key} className={i < reached ? "step step--done" : i === reached ? "step step--now" : "step"}
            aria-current={i === reached ? "step" : undefined}>
            <span className="step__n">{i + 1}</span>
            <span>{step.label}</span>
          </li>
        ))}
      </ol>

      <div className="with-trace">
        <div className="with-trace__main">
          <div className="board band-ink signal-grid--ink" aria-live="polite" aria-label="Runs so far">
            {runs.length === 0 ? (
              <p className="board__empty">{current === "queued" ? "Waiting for a free slot." : "Runs appear here as each task finishes."}</p>
            ) : (
              models.map((model) => (
                <div className="board__row" key={model}>
                  <span className="board__model">{shortModel(model)}</span>
                  <span className="board__cells">
                    {runs.map((r, i) => r.model !== model ? null : (
                      <button key={i} type="button" aria-pressed={i === shownIndex}
                        className={`cell ${r.passed ? "cell--pass" : "cell--fail"} ${r.phase === "after" ? "cell--after" : ""}`}
                        onClick={() => setPicked(i)}>
                        <span className="visually-hidden">{r.task_id} {r.phase}: {r.passed ? "passed" : "failed"}. Show trace.</span>
                      </button>
                    ))}
                  </span>
                  <span className="board__score num">
                    {runs.filter((r) => r.model === model && r.passed).length}/{runs.filter((r) => r.model === model).length}
                  </span>
                </div>
              ))
            )}
            <p className="board__key">Filled: passed. Outlined: failed. Underlined: after the fix. Pick a cell to see its trace.</p>
          </div>

          {tools.length ? (
            <RouteMap tools={tools} lit={lit} current={ended ? null : lastCalled}
              caption="Each tool lights up when an agent calls it: amber if that run passed, outlined if it failed." />
          ) : null}

          <ul className="log" aria-label="Latest steps">
            {lines.map((line, i) => <li key={i}>{line}</li>)}
          </ul>
          {picked !== null ? (
            <button type="button" className="linkish" onClick={() => setPicked(null)}>Follow newest run</button>
          ) : null}
        </div>

        <TracePanel live={!ended && picked === null}
          task={shown ? tasks.find((t) => t.id === shown.task_id) : undefined}
          runs={shown ? [shown] : []} selected={0} onSelect={() => undefined} />
      </div>
    </section>
  );
}
