import { shortModel, type Run, type Task } from "./api";

export const LABELS: Record<string, string> = {
  WRONG_TOOL: "Picked the wrong tool",
  BAD_ARGS: "Right tool, wrong inputs",
  NO_TOOL_USED: "Answered without a tool",
  UNCLEAR_ERROR: "Hit an error, did not recover",
  TOO_MANY_STEPS: "Went in circles",
  ENV_ERROR: "Network problem, not counted",
};

type Props = { task: Task | undefined; runs: Run[]; selected: number; onSelect: (i: number) => void; live?: boolean };

// One run drawn as a route: the request, each tool call (on or off the expected route),
// the answer, and the judge's verdict with its reason. Expected route shown above to compare.
export default function TracePanel({ task, runs, selected, onSelect, live = false }: Props) {
  if (!task) {
    return (
      <aside className="trace" aria-label="Run trace">
        <h2>Trace</h2>
        <p className="muted">{live ? "The first finished run appears here." : "Pick a task to see what the agent did, step by step."}</p>
      </aside>
    );
  }
  const run = runs[Math.min(selected, runs.length - 1)];
  // Older saved reports only kept tool names, not the expected inputs.
  const steps = task.steps ?? task.expected.map((tool) => [{ tool, args: {} }]);
  const expectedTools = new Set(steps.flat().map((s) => s.tool));

  return (
    <aside className="trace" aria-label="Run trace">
      <div className="trace__head">
        <h2>Trace</h2>
        {live ? <span className="live-tag">live</span> : null}
      </div>
      <p className="trace__task">{task.task}</p>

      {runs.length > 1 ? (
        <div className="choice" role="group" aria-label="Which run">
          {runs.map((r, i) => (
            <button key={i} type="button" className="choice__cell" aria-pressed={i === selected} onClick={() => onSelect(i)}>
              {shortModel(r.model)}{r.phase === "after" ? " after fix" : ""}
            </button>
          ))}
        </div>
      ) : null}

      <div className="expected">
        <h3>Expected route</h3>
        {steps.length === 0 ? <p>No tool: nothing here can do this.</p> : (
          <ol>
            {steps.map((step, i) => (
              <li key={i}>
                {step.map((alt, j) => (
                  <span key={alt.tool}>
                    {j > 0 ? " or " : ""}<code>{alt.tool}</code>
                    {Object.entries(alt.args).map(([k, v]) => <span key={k} className="muted"> {k}: {v}</span>)}
                  </span>
                ))}
              </li>
            ))}
          </ol>
        )}
      </div>

      {!run ? <p className="muted">No run yet for this task.</p> : (
        <ol className="stops" aria-label="What the agent did">
          <li className="stop stop--start">
            <span className="stop__name">Request</span>
            <span className="stop__body">{task.task}</span>
          </li>
          {run.calls.map((call, i) => {
            const onRoute = expectedTools.has(call.tool);
            return (
              <li key={i} className={`stop ${onRoute ? "stop--on" : "stop--off"} ${call.is_error ? "stop--error" : ""}`}>
                <span className="stop__name">
                  Called <code>{call.tool}</code>
                  <span className="stop__tag">{onRoute ? "on route" : "off route"}</span>
                </span>
                {Object.keys(call.args).length ? (
                  <dl className="args">
                    {Object.entries(call.args).map(([k, v]) => (
                      <div key={k}><dt>{k}</dt><dd>{JSON.stringify(v)}</dd></div>
                    ))}
                  </dl>
                ) : <span className="stop__body muted">no inputs</span>}
                <span className="stop__result">
                  {call.is_error ? "Error: " : "Result: "}{call.output ? call.output.slice(0, 220) : "(empty)"}
                </span>
              </li>
            );
          })}
          {run.answer ? (
            <li className="stop stop--answer">
              <span className="stop__name">Answer</span>
              <span className="stop__body">{run.answer.slice(0, 260)}</span>
            </li>
          ) : null}
          <li className={run.passed ? "stop stop--verdict stop--pass" : "stop stop--verdict stop--fail"}>
            <span className="stop__name">{run.passed ? "Passed" : `Failed: ${LABELS[run.label ?? ""] ?? run.label}`}</span>
            <span className="stop__body">{run.why}</span>
          </li>
        </ol>
      )}
    </aside>
  );
}
