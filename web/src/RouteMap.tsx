import type { CSSProperties } from "react";

// The route an AI agent takes: agent -> your MCP server -> one of your tools.
// Drawn like a transit map. During a scan, the tool an agent just called lights up:
// cobalt while live, amber when that run passed, outlined when it failed.

export type Lit = Record<string, "pass" | "fail">;

type Props = { tools: string[]; lit?: Lit; current?: string | null; caption?: string };

const W = 560;
const H = 340;
const AGENT = { x: 48, y: H / 2 };
const SERVER = { x: 236, y: H / 2 };
const TOOL_X = 400;
const MAX_TOOLS = 6;

export default function RouteMap({ tools, lit = {}, current = null, caption }: Props) {
  const shown = tools.slice(0, MAX_TOOLS);
  const more = tools.length - shown.length;
  const gap = shown.length > 1 ? (H - 80) / (shown.length - 1) : 0;
  const ys = shown.map((_, i) => (shown.length > 1 ? 40 + i * gap : H / 2));

  return (
    <figure className="routemap">
      <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-labelledby="routemap-title">
        <title id="routemap-title">
          An AI agent reaches your MCP server, which offers {tools.length} tools. {current ? `Now calling ${current}.` : ""}
        </title>
        <line className={current ? "route route--live" : "route"} x1={AGENT.x} y1={AGENT.y} x2={SERVER.x} y2={SERVER.y} />
        {shown.map((tool, i) => {
          const y = ys[i];
          const state = current === tool ? "live" : lit[tool] ?? "idle";
          const bend = SERVER.x + 60;
          return (
            <g key={tool} className={`branch branch--${state}`} style={{ "--i": i } as CSSProperties}>
              <path className="route" d={`M ${SERVER.x} ${SERVER.y} H ${bend} V ${y} H ${TOOL_X}`} />
              <rect className="station" x={TOOL_X - 8} y={y - 8} width="16" height="16" />
              <text className="station-label" x={TOOL_X + 18} y={y + 5}>{clip(tool)}</text>
            </g>
          );
        })}
        {more > 0 ? <text className="station-label muted-label" x={TOOL_X + 18} y={H - 6}>and {more} more</text> : null}
        <g className="hub">
          <rect className="station station--big" x={AGENT.x - 14} y={AGENT.y - 14} width="28" height="28" />
          <text className="station-label" x={AGENT.x - 14} y={AGENT.y + 38}>AI agent</text>
          <rect className="station station--server" x={SERVER.x - 16} y={SERVER.y - 16} width="32" height="32" />
          <text className="station-label" x={SERVER.x - 36} y={SERVER.y + 40}>MCP server</text>
        </g>
      </svg>
      {caption ? <figcaption>{caption}</figcaption> : null}
    </figure>
  );
}

function clip(name: string) {
  return name.length > 20 ? `${name.slice(0, 19)}…` : name;
}
