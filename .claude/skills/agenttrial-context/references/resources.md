# Resources for AgentTrial

## Evaluation methods
- GitHub MCP server offline eval (fulfillment → evaluation → summarization; precision/recall/F1; confusion matrix; 4 argument metrics; admits small benchmark volume and single-call only): https://github.blog/ai-and-ml/generative-ai/measuring-what-matters-how-offline-evaluation-of-github-mcp-server-works/
- MCP-Bench (task synthesis from dependency chains, fuzzy tasks, 20-round cap, judge stabilization): https://github.com/Accenture/mcp-bench and https://arxiv.org/html/2508.20453
- BFCL AST argument matching: https://gorilla.cs.berkeley.edu/blogs/8_berkeley_function_calling_leaderboard.html
- tau-bench pass^k (consistency over k trials): https://arxiv.org/html/2406.12045
- Small-sample intervals for evals (use Wilson): https://arxiv.org/pdf/2503.01747 and paired comparisons: https://arxiv.org/pdf/2411.00640
- Tool position bias: https://arxiv.org/pdf/2505.18135

## Tool descriptions
- "MCP Tool Descriptions Are Smelly" (6 components, 97% smelly, +5.85pp success but +67% steps, 16.67% regressions): https://arxiv.org/abs/2602.14878
- "From Docs to Descriptions" (18 smells, 4 dimensions; functionality fixes help selection most): https://arxiv.org/html/2602.18914v1
- Anthropic, Writing tools for agents: https://www.anthropic.com/engineering/writing-tools-for-agents
- github-mcp-readonly (self-reported; its tuning-set rewrites all lowered held-out accuracy): https://pypi.org/project/github-mcp-readonly/

## MCP
- Spec and docs: https://modelcontextprotocol.io (see `mcp-facts.md`)
- Python SDK: https://py.sdk.modelcontextprotocol.io
- Inspector: https://github.com/modelcontextprotocol/inspector
- Public remote servers: https://github.com/jaw9c/awesome-remote-mcp-servers
- Customer.io lessons: https://customer.io/learn/how-we-work/shipping-mcp-server-lessons

Always check current documentation for SDK imports and model names before using them.
