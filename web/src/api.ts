// Typed calls to the AgentTrial API (src/api/app.py). Shapes mirror the Python code.

export type Finding = { severity: "high" | "medium" | "low"; rule: string; message: string; fix: string };
export type ToolGrade = { name: string; score: number; grade: string; findings: Finding[]; tokens: number };
export type Instant = {
  score: number; grade: string; tools: ToolGrade[]; tokens: number; notes: string[];
  lookalikes: { tools: string[]; similarity: number }[];
};
export type Safety = "read-only" | "likely-read-only" | "unsure" | "write";
export type CheckResult = {
  target: string; instant: Instant;
  tools: { name: string; description: string; safety: Safety; inputs: string[] }[];
};

export type Summary = {
  runs: number; judged: number; passed: number; range: [number, number]; env_errors: number;
  labels: Record<string, number>;
  per_model: Record<string, { passed: number; judged: number; pass_all_trials: number }>;
  confusion: Record<string, Record<string, number>>;
  flaky: string[]; avg_steps: number; avg_tokens: number;
};
export type Split = { all: Summary; tuning: Summary; heldout: Summary };
export type Pair = { fixed: number; broken: number; before: number; after: number; pairs: number };
export type Scores = { before: Split; after: Split | null; proof: { tuning: Pair; heldout: Pair } | null; accepted: boolean };

export type Call = { tool: string; args: Record<string, unknown>; is_error: boolean; output: string };
export type Run = {
  phase: "before" | "after" | null; task_id: string; model: string; trial: number; passed: boolean;
  label: string | null; why: string; steps: number; answer: string; calls: Call[];
};
export type Task = {
  id: string; split: "tuning" | "heldout"; task: string; expected: string[];
  steps: { tool: string; args: Record<string, string> }[][];
};
export type View = {
  id: string; target: string; status: string; stop_reason: string | null; models: string[]; trials: number;
  instant: Instant | null; tools: { name: string; description: string }[]; tested_tools: string[]; own_key?: boolean;
  tasks: Task[];
  dropped: { task: string; reason: string }[];
  fixes: Record<string, { description?: string; params?: Record<string, string>; why?: string }>;
  runs: Run[]; llm: { calls: number; tokens: number }; scores?: Scores;
};
export type JobStatus = { id: string; status: "queued" | "running" | "done" | "stopped" | "failed"; error: string | null };
export type ScanEvent =
  | { seq: number; step: "run"; data: Run }
  | { seq: number; step: "tasks"; data: Task[] }
  | { seq: number; step: string; data: string };
export type AiKey = { provider: "groq" | "gemini"; key: string };

// An API error; `oauth` means the MCP server needs a login and offers "Sign in with ...".
export class ApiError extends Error {
  constructor(message: string, readonly oauth = false) { super(message); }
}

async function call<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(path, { headers: { "Content-Type": "application/json" }, credentials: "same-origin", ...init });
  } catch {
    throw new ApiError("Could not reach AgentTrial. Check your connection and try again.");
  }
  const body = await response.json().catch(() => ({}));
  if (!response.ok) throw new ApiError(body.error ?? body.detail?.[0]?.msg ?? `Request failed (${response.status}).`, Boolean(body.oauth));
  return body as T;
}

// Open the MCP server's own sign-in page; resolves true when that window reports success.
export async function signIn(url: string): Promise<boolean> {
  const { url: link } = await call<{ url: string }>("/api/oauth/start", { method: "POST", body: JSON.stringify({ url }) });
  const popup = window.open(link, "agenttrial-signin", "width=520,height=720");
  if (!popup) throw new ApiError("Your browser blocked the sign-in window. Allow pop-ups for this site and try again.");
  return new Promise((resolve) => {
    const onMessage = (event: MessageEvent) => {
      if (event.origin !== window.location.origin || typeof event.data?.agenttrialSignIn !== "boolean") return;
      cleanup();
      resolve(event.data.agenttrialSignIn);
    };
    const timer = window.setInterval(() => { if (popup.closed) { cleanup(); resolve(false); } }, 800);
    const cleanup = () => { window.removeEventListener("message", onMessage); window.clearInterval(timer); };
    window.addEventListener("message", onMessage);
  });
}

export const checkServer = (url: string, headers: Record<string, string>) =>
  call<CheckResult>("/api/check", { method: "POST", body: JSON.stringify({ url, headers }) });

export const startScan = (url: string, headers: Record<string, string>, confirmed: string[], ai: AiKey | null) =>
  call<{ id: string }>("/api/scans", {
    method: "POST", body: JSON.stringify({ url, headers, confirmed_tools: confirmed, agree: true, ai }),
  });

export const shortModel = (model: string) => model.split(":").pop()?.split("/").pop() ?? model;

export const loadScan = (id: string) =>
  call<{ job: JobStatus; result: View | null }>(`/api/scans/${encodeURIComponent(id)}`);

export function watchScan(id: string, onEvent: (event: ScanEvent) => void, onEnd: () => void) {
  const source = new EventSource(`/api/scans/${encodeURIComponent(id)}/events`);
  source.onmessage = (message) => {
    const event = JSON.parse(message.data) as ScanEvent;
    onEvent(event);
    if (event.step === "status" && ["done", "stopped", "failed"].includes(event.data as string)) {
      source.close();
      onEnd();
    }
  };
  source.onerror = () => { source.close(); onEnd(); };
  return () => source.close();
}

export const pct = (part: number, whole: number) => (whole ? Math.round((part / whole) * 100) : 0);
