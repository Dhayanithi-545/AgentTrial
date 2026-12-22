"""AgentTrial engine: test whether AI agents can use an MCP server.

Modules, in the order a scan uses them:
  settings  folders, AI providers, limits, .env, certificates
  connect   connect to a server (with login headers), list tools, call a tool
  safety    which tools the agent may call
  llm       talk to AI models (cache, rate limit, budget)
  runner    the agent loop: model -> tool call -> result -> repeat
  judge     fixed rules decide pass or fail, and why
  metrics   scores with honest ranges, before/after compare
  fixer     rewrite weak descriptions; draft tasks
  report    the Markdown report
"""
