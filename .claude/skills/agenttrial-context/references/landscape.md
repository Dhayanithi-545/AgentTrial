# Competitive landscape (researched 2026-12-14; re-check before quoting)

| Product | What it does | Gap vs AgentTrial |
|---|---|---|
| MCPJam Inspector + evals | Write expected tool calls, run across LLMs, CLI/CI. Partly open source; evals under enterprise license. | DIY: no task writing, root-cause labels, rewrites or held-out proof. Biggest DIY threat. |
| Arcade `arcade evals` + ToolBench | Tool selection/arg critics, multiple runs. ToolBench grades ~42k servers A+–F. | No rewrite + proof service. |
| mcp-evals, mcp-gauntlet, mcpvals | Open-source harnesses, CI actions. | DIY, no fixes. |
| Glama TDQS, Smithery score, mcpgrade, "Is Your MCP Ready?" | Static description scores, some with fix prompts. Free. | No agent runs, no proof. Our "free scan" competes with these. |
| Opik tool optimizer | Rewrites tool descriptions against a dataset + metric. | Closest tech overlap; held-out handling unclear; DIY. |
| Anthropic "Writing tools for agents" | Public guide: evals + let Claude optimize tools + held-out check. | Anyone can do it free; we sell doing it for them. |
| promptfoo (OpenAI acquired, 2026), DeepEval, Braintrust, LangSmith, Phoenix, Inspect AI | General eval frameworks with MCP/tool metrics. | Frameworks, not a service. |
| MCPcat, Shinzo | MCP analytics of real traffic. | Observe, don't test or fix. |
| MCP-Bench, MCP-Universe, MCPMark, LiveMCPBench, MCP-Atlas | Academic benchmarks ranking models. | Rank models, not your server; borrow task design. |

## Ideas worth borrowing
1. Glama scoring: 60% average tool score + 40% worst tool score.
2. Arcade critics: exact vs fuzzy per argument, multiple runs.
3. MCPMark: code-checked results, not LLM judges.
4. Monitor as a GitHub Action in the client's CI.
5. Percentile vs other servers in the free scan.

## Market notes
- awesome-remote-mcp-servers: ~130 servers. Official registry: ~87k entries (third-party count), mostly hobby projects.
- One scan of 222 YC companies found none had shipped an MCP server. Target list must be built by hand.

## Risks
Free DIY substitutes; platforms adding "auto-fix + proof"; small market; improving models shrink the problem; multi-model repeated runs cost money; clients must trust a stranger with server access.
