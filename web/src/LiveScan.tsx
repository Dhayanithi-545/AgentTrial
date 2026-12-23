import { useEffect, useRef, useState } from "react";
import { watchScan, type ScanEvent } from "./api";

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

type Cell = { model: string; task: string; passed: boolean; label: string | null; phase: "before" | "after" };

export default function LiveScan({ id, onDone, onNew }: { id: string; onDone: () => void; onNew: () => void }) {
  const [current, setCurrent] = useState("queued");
  const [lines, setLines] = useState<string[]>([]);
  const [cells, setCells] = useState<Cell[]>([]);
  const [ended, setEnded] = useState(false);
  const done = useRef(onDone);
  done.current = onDone;

  useEffect(() => {
    let phase: "before" | "after" = "before";
    const stop = watchScan(id, (event: ScanEvent) => {
      if (event.step === "run" && typeof event.data !== "string") {
        const d = event.data;
        setCells((now) => [...now, { model: d.model, task: d.task_id, passed: d.passed, label: d.label, phase }]);
        return;
      }
      if (event.step === "run_after") phase = "after";
      if (STEPS.some((s) => s.key === event.step)) setCurrent(event.step);
      if (event.step !== "status") setLines((now) => [...now.slice(-5), String(event.data)]);
    }, () => { setEnded(true); done.current(); });
    return stop;
  }, [id]);

  const reached = STEPS.findIndex((s) => s.key === current);
  const models = [...new Set(cells.map((c) => c.model))];

  return (
    <section className="live" aria-labelledby="live-title">
      <div className="live__head">
        <h1 id="live-title">Scan running</h1>
        <button type="button" className="btn btn--quiet btn--small" onClick={onNew}>Check another server</button>
      </div>
      <p className="muted">You can leave this page: the link in your address bar opens the report when it is ready.</p>

      <ol className="steps" aria-label="Scan steps">
        {STEPS.map((step, i) => (
          <li key={step.key} className={i < reached ? "step step--done" : i === reached ? "step step--now" : "step"}
            aria-current={i === reached ? "step" : undefined}>
            <span className="step__n">{i + 1}</span>
            <span>{step.label}</span>
          </li>
        ))}
      </ol>

      <div className="board band-ink" aria-live="polite" aria-label="Runs so far">
        {cells.length === 0 ? (
          <p className="board__empty">{current === "queued" ? "Waiting for a free slot." : "Runs appear here as each task finishes."}</p>
        ) : (
          models.map((model) => (
            <div className="board__row" key={model}>
              <span className="board__model">{model.split(":").pop()}</span>
              <span className="board__cells">
                {cells.filter((c) => c.model === model).map((c, i) => (
                  <span key={i} className={`cell ${c.passed ? "cell--pass" : "cell--fail"} ${c.phase === "after" ? "cell--after" : ""}`}
                    title={`${c.task} ${c.phase}: ${c.passed ? "passed" : c.label}`}>
                    <span className="visually-hidden">{c.task} {c.phase} {c.passed ? "passed" : `failed, ${c.label}`}</span>
                  </span>
                ))}
              </span>
              <span className="board__score num">
                {cells.filter((c) => c.model === model && c.passed).length}/{cells.filter((c) => c.model === model).length}
              </span>
            </div>
          ))
        )}
        <p className="board__key">Filled: passed. Outlined: failed. After the fix, cells sit on a line.</p>
      </div>

      <ul className="log" aria-label="Latest steps">
        {lines.map((line, i) => <li key={i}>{line}</li>)}
      </ul>
      {ended ? <p className="muted">Finished. Loading the report.</p> : null}
    </section>
  );
}
