import type { FormEvent } from "react";

export type Login = { name: string; value: string }[];

const EXAMPLES = ["https://learn.microsoft.com/api/mcp", "https://mcp.deepwiki.com/mcp"];

type Props = {
  url: string; onUrl: (url: string) => void;
  login: Login; onLogin: (login: Login) => void;
  busy: boolean; error: string | null; onSubmit: () => void;
  onSignIn?: () => void; // shown when the server needs a login and offers OAuth sign-in
};

const hostOf = (url: string) => { try { return new URL(url).host; } catch { return "the server"; } };

export default function ConnectForm({ url, onUrl, login, onLogin, busy, error, onSubmit, onSignIn }: Props) {
  function submit(event: FormEvent) {
    event.preventDefault();
    onSubmit();
  }
  const setRow = (i: number, key: "name" | "value", value: string) =>
    onLogin(login.map((row, j) => (j === i ? { ...row, [key]: value } : row)));

  return (
    <form className="connect" onSubmit={submit} noValidate>
      <div className="field">
        <label htmlFor="server-url">MCP server link</label>
        <div className="connect__row">
          <input id="server-url" name="url" type="url" inputMode="url" autoComplete="url" spellCheck={false}
            className="input" placeholder="https://example.com/mcp" value={url} required
            aria-invalid={error ? true : undefined} aria-describedby="server-url-help"
            onChange={(e) => onUrl(e.target.value)} />
          <button type="submit" className="btn btn--primary" disabled={busy || !url.trim()} aria-busy={busy || undefined}>
            {busy ? <><span className="spinner keep-motion" aria-hidden="true" />Checking</> : "Check server"}
          </button>
        </div>
        <p id="server-url-help" className={error ? "help help--error" : "help"} role={error ? "alert" : undefined}>
          {error ?? "A public Streamable HTTP link, usually ending in /mcp."}
        </p>
        {onSignIn ? (
          <div className="signin">
            <button type="button" className="btn" onClick={onSignIn}>Sign in with {hostOf(url)}</button>
            <span className="help">Opens the server’s own sign-in page. The token stays in memory for this visit only.</span>
          </div>
        ) : null}
      </div>

      <p className="examples">
        <span>Try a public server:</span>
        {EXAMPLES.map((example) => (
          <button key={example} type="button" className="linkish" onClick={() => onUrl(example)}>
            {new URL(example).host}
          </button>
        ))}
      </p>

      <details className="login" open={login.length > 0}>
        <summary>This server needs a login</summary>
        <p className="help">Paste a token or API key header. It is used for this check and scan only, never saved.</p>
        {login.map((row, i) => (
          <div className="login__row" key={i}>
            <input className="input" aria-label={`Header ${i + 1} name`} placeholder="Authorization" autoComplete="off"
              value={row.name} onChange={(e) => setRow(i, "name", e.target.value)} />
            <input className="input" aria-label={`Header ${i + 1} value`} placeholder="Bearer your-token" type="password"
              autoComplete="off" value={row.value} onChange={(e) => setRow(i, "value", e.target.value)} />
            <button type="button" className="btn btn--quiet btn--small" onClick={() => onLogin(login.filter((_, j) => j !== i))}>
              Remove
            </button>
          </div>
        ))}
        {login.length < 5 ? (
          <button type="button" className="btn btn--quiet btn--small"
            onClick={() => onLogin([...login, { name: login.length ? "" : "Authorization", value: "" }])}>
            Add header
          </button>
        ) : null}
      </details>
    </form>
  );
}
