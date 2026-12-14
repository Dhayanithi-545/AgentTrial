# Install the AgentTrial skills in Claude Code

Seven skills are in this bundle. Each is a folder with a `SKILL.md` file.

## Option A: for this project only (recommended)

From the root of your AgentTrial project:

```bash
mkdir -p .claude/skills
unzip ~/Downloads/agenttrial-skills.zip -d /tmp/agenttrial-skills
cp -r /tmp/agenttrial-skills/agenttrial-skills/* .claude/skills/
ls .claude/skills
```

## Option B: for every project on your laptop

```bash
mkdir -p ~/.claude/skills
unzip ~/Downloads/agenttrial-skills.zip -d /tmp/agenttrial-skills
cp -r /tmp/agenttrial-skills/agenttrial-skills/* ~/.claude/skills/
```

Restart Claude Code. Then check with: "What skills do you have for AgentTrial?"

## The seven skills

| Skill | Claude Code uses it when |
|---|---|
| agenttrial-context | Any work on AgentTrial or MCP evaluation; gives the product background |
| agenttrial-phase-mentor | Building, planning, choosing tech; enforces phase-by-phase work and explaining every file |
| mcp-agent-eval-design | Task generation, runner, judge, metrics, benchmarks |
| mcp-safe-testing | Before touching any third-party server; connector and safety code |
| tool-description-rewriting | The fixer; rewriting descriptions and error messages |
| agenttrial-report-writer | Scan reports, case studies, public benchmarks |
| agenttrial-gtm-outreach | Targets, cold email, LinkedIn, Reddit, X, pricing tests |

Put `AGENTTRIAL_BUILD_PROMPT.md` as your first message. The skills load automatically when their topics come up.
