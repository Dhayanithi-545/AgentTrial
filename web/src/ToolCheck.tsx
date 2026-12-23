import { useState } from "react";
import type { CheckResult, Safety } from "./api";

const SAFETY_TEXT: Record<Safety, string> = {
  "read-only": "Reads only",
  "likely-read-only": "Probably reads only",
  unsure: "Unclear",
  write: "Changes data, never called",
};

type Props = { check: CheckResult; busy: boolean; error: string | null; onScan: (confirmed: string[]) => void };

export default function ToolCheck({ check, busy, error, onScan }: Props) {
  const grades = Object.fromEntries(check.instant.tools.map((t) => [t.name, t]));
  const askable = check.tools.filter((t) => t.safety === "likely-read-only" || t.safety === "unsure");
  const [confirmed, setConfirmed] = useState<string[]>(askable.filter((t) => t.safety === "likely-read-only").map((t) => t.name));
  const [agree, setAgree] = useState(false);
  const callable = check.tools.filter((t) => t.safety === "read-only" || confirmed.includes(t.name)).length;
  const toggle = (name: string) =>
    setConfirmed((now) => (now.includes(name) ? now.filter((n) => n !== name) : [...now, name]));

  return (
    <section className="check" aria-labelledby="check-title">
      <div className="check__head">
        <div>
          <h2 id="check-title">{check.tools.length} tools on {new URL(check.target).host}</h2>
          <p className="muted">Description quality, graded by fixed rules. No AI was used yet.</p>
        </div>
        <div className="plate" aria-label={`Description grade ${check.instant.grade}, ${check.instant.score} out of 100`}>
          <span className="plate__label">Grade</span>
          <span className="plate__figure">{check.instant.grade}</span>
          <span className="plate__unit">{check.instant.score}/100</span>
        </div>
      </div>

      <div className="table-wrap">
        <table>
          <thead>
            <tr><th scope="col">Tool</th><th scope="col">Safety</th><th scope="col" className="num">Grade</th>
              <th scope="col">Main problem</th><th scope="col">Let agents call it</th></tr>
          </thead>
          <tbody>
            {check.tools.map((tool) => {
              const grade = grades[tool.name];
              const ask = tool.safety === "likely-read-only" || tool.safety === "unsure";
              return (
                <tr key={tool.name}>
                  <th scope="row" className="tool-name">{tool.name}</th>
                  <td>{SAFETY_TEXT[tool.safety]}</td>
                  <td className="num">{grade ? `${grade.grade} ${grade.score}` : ""}</td>
                  <td className="problem">{grade?.findings[0]?.message ?? "None found"}</td>
                  <td>
                    {tool.safety === "read-only" ? "Yes" : null}
                    {tool.safety === "write" ? "No" : null}
                    {ask ? (
                      <label className="check-box">
                        <input type="checkbox" checked={confirmed.includes(tool.name)} onChange={() => toggle(tool.name)} />
                        <span>Allow</span>
                      </label>
                    ) : null}
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {check.instant.lookalikes.length || check.instant.notes.length ? (
        <ul className="notes">
          {check.instant.lookalikes.map((pair) => (
            <li key={pair.tools.join()}>Agents may mix up <code>{pair.tools[0]}</code> and <code>{pair.tools[1]}</code>.</li>
          ))}
          {check.instant.notes.map((note) => <li key={note}>{note}</li>)}
        </ul>
      ) : null}

      <div className="scan-start">
        <h2>Run the full scan</h2>
        <p className="muted">AI writes realistic tasks, two models try them, a fixer rewrites weak descriptions and we re-test. About 5 to 10 minutes.</p>
        <label className="check-box">
          <input type="checkbox" checked={agree} onChange={(e) => setAgree(e.target.checked)} />
          <span>I own this server or I am allowed to test it.</span>
        </label>
        <div className="scan-start__row">
          <button type="button" className="btn btn--primary" disabled={busy || !agree || callable === 0}
            aria-busy={busy || undefined} onClick={() => onScan(confirmed)}>
            {busy ? <><span className="spinner keep-motion" aria-hidden="true" />Starting</> : `Scan ${callable} tools`}
          </button>
          {callable === 0 ? <p className="help">Allow at least one tool to scan.</p> : null}
        </div>
        {error ? <p className="help help--error" role="alert">{error}</p> : null}
      </div>
    </section>
  );
}

ToolCheck.Skeleton = function Skeleton() {
  return (
    <section className="check" aria-busy="true" aria-label="Reading the server's tools">
      <p className="muted">Connecting and reading the tool list.</p>
      <div className="skeleton" aria-hidden="true">
        {[0, 1, 2, 3].map((i) => <div className="skeleton__row" key={i} />)}
      </div>
    </section>
  );
};
