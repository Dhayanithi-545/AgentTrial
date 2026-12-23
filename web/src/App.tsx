import { useEffect, useState } from "react";
import { ApiError, checkServer, loadScan, signIn, startScan, type AiKey, type CheckResult, type View } from "./api";
import ConnectForm, { type Login } from "./ConnectForm";
import HowItWorks from "./HowItWorks";
import RouteMap from "./RouteMap";

const EXAMPLE_TOOLS = ["search_docs", "fetch_page", "list_versions", "get_example"];
import ToolCheck from "./ToolCheck";
import LiveScan from "./LiveScan";
import Report from "./Report";

// The flow: paste a link -> Instant Check (seconds, no AI) -> full scan (live) -> report.
// The scan id lives in the URL (?scan=...), so a report can be shared and reopened.
type Stage =
  | { name: "start" }
  | { name: "checked"; check: CheckResult }
  | { name: "scanning"; id: string }
  | { name: "report"; view: View };

const scanInUrl = () => new URLSearchParams(window.location.search).get("scan");

function setScanInUrl(id: string | null) {
  const url = new URL(window.location.href);
  if (id) url.searchParams.set("scan", id);
  else url.searchParams.delete("scan");
  window.history.pushState({}, "", url);
}

export default function App() {
  const [stage, setStage] = useState<Stage>({ name: "start" });
  const [url, setUrl] = useState("");
  const [login, setLogin] = useState<Login>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [canSignIn, setCanSignIn] = useState(false);

  async function openScan(id: string) {
    setError(null);
    try {
      const { job, result } = await loadScan(id);
      if (result && job.status !== "running" && job.status !== "queued") setStage({ name: "report", view: result });
      else if (job.status === "failed") setError(job.error ?? "This scan failed.");
      else setStage({ name: "scanning", id });
    } catch (err) {
      setError((err as Error).message);
      setStage({ name: "start" });
    }
  }

  useEffect(() => {
    const id = scanInUrl();
    if (id) void openScan(id);
    const onBack = () => { const back = scanInUrl(); if (back) void openScan(back); else setStage({ name: "start" }); };
    window.addEventListener("popstate", onBack);
    return () => window.removeEventListener("popstate", onBack);
  }, []);

  const headers = () => Object.fromEntries(login.filter((h) => h.name && h.value).map((h) => [h.name, h.value]));

  async function onCheck() {
    setBusy(true);
    setError(null);
    setCanSignIn(false);
    try {
      setStage({ name: "checked", check: await checkServer(url, headers()) });
    } catch (err) {
      setError((err as Error).message);
      setCanSignIn(err instanceof ApiError && err.oauth);
      setStage({ name: "start" });
    } finally {
      setBusy(false);
    }
  }

  async function onSignIn() {
    setError(null);
    try {
      if (await signIn(url)) await onCheck();
      else setError("Sign-in did not finish. Try again, or add a token instead.");
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function onScan(confirmed: string[], ai: AiKey | null) {
    setBusy(true);
    setError(null);
    try {
      const { id } = await startScan(url, headers(), confirmed, ai);
      setScanInUrl(id);
      setStage({ name: "scanning", id });
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setBusy(false);
    }
  }

  function onNew() {
    setScanInUrl(null);
    setStage({ name: "start" });
    setError(null);
  }

  return (
    <>
      <header className="topbar">
        <div className="container topbar__row">
          <a className="wordmark" href="/" aria-label="AgentTrial home" onClick={(e) => { e.preventDefault(); onNew(); }}>
            AgentTrial
          </a>
          <a className="topbar__link" href="/api/docs">API</a>
        </div>
      </header>

      <main className="container page">
        {stage.name === "scanning" || stage.name === "report" ? null : (
          <section className="intro signal-grid" aria-labelledby="intro-title">
            <div className="intro__text">
              <h1 id="intro-title">Can AI agents use your MCP server?</h1>
              <p className="lead">Agents try real tasks on your tools. You see where they fail and why.</p>
              <ConnectForm url={url} onUrl={setUrl} login={login} onLogin={setLogin} busy={busy && stage.name === "start"}
                onSignIn={canSignIn && stage.name === "start" ? onSignIn : undefined}
                onSubmit={onCheck} error={stage.name === "start" ? error : null} />
            </div>
            <RouteMap
              tools={stage.name === "checked" ? stage.check.tools.map((t) => t.name) : EXAMPLE_TOOLS}
              caption={stage.name === "checked" ? "Your server's tools." : "An example route. Your own tools appear here after the check."} />
          </section>
        )}
        {stage.name === "start" && !busy ? <HowItWorks /> : null}

        {busy && stage.name === "start" ? <ToolCheck.Skeleton /> : null}
        {stage.name === "checked" ? (
          <ToolCheck check={stage.check} busy={busy} error={error} onScan={onScan} />
        ) : null}
        {stage.name === "scanning" ? (
          <LiveScan id={stage.id} onDone={() => void openScan(stage.id)} onNew={onNew} />
        ) : null}
        {stage.name === "report" ? <Report view={stage.view} onNew={onNew} /> : null}
        {stage.name !== "start" && stage.name !== "checked" && error ? <p className="alert" role="alert">{error}</p> : null}
      </main>

      <footer className="container footer">
        <p>AgentTrial only calls tools that read. Login details are used for one scan and never stored.</p>
      </footer>
    </>
  );
}
