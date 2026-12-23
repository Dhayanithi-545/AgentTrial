# AgentTrial go-to-market kit

For Dhayanithi. Plan: **proof first**. Publish real benchmark results, then contact each company
with **their own** result. Claude drafts; you review and send every message yourself.

## 1. The offer (one line)

> Paste your MCP server link: AI agents try real tasks on it, and you see where they fail, why,
> and the rewritten tool descriptions that fix it, proven on tasks the fixer never saw.

- **Free:** the web app scan (Instant Check + a short AI scan).
- **Paid (test these prices, do not fix them yet):** one-time audit ~$149 to $299 (more tasks, 3+ models,
  3 trials, a fix patch and a re-test call); monitor ~$99 to $199 per month (re-scan after each release).

## 2. Who to contact (build the list by hand)

1. Startups of about 5 to 100 people with a **remote** MCP server launched in the last 3 months.
2. Sources: github.com/jaw9c/awesome-remote-mcp-servers, the official MCP registry, launch posts on
   X, LinkedIn, Product Hunt and Hacker News, company changelogs.
3. Rank: newest launch, most tools, can pay. Skip health, finance and children unless you approve a
   descriptions-only review.
4. Tier 1 = open server (scan today). Tier 2 = free account. Tier 3 = OAuth with a free tier
   (AgentTrial's "Sign in with the server" handles it).
5. Before each message: 5 minutes of research (product, founder/CTO, launch post, one docs detail).
   Log it in `.claude/skills/agenttrial-gtm-outreach/assets/outreach-tracker.csv`.

## 3. Message templates

Rules: under 90 words, one real finding, one call to action, no pricing, opt-out line. Never call a
quality finding a "vulnerability". Only numbers from a real scan you ran.

**Cold email.** Subject: `Agents completed [X] of [Y] tasks on [Company]'s MCP server`

> Hi [Name], I'm Dhayanithi. I test how AI agents handle MCP servers. I ran [Y] realistic tasks
> against [Company]'s public server with [N] models; [X] passed. Most failures trace to
> [tool]: [one-line reason from the trace]. The attached one-page report has a suggested rewrite
> and a re-test. No charge. Happy to run a fuller audit on your side if useful.
> (Reply "no" and I won't follow up.)

**Follow-ups:** once after 3 days with something new (for example the re-test result), once after
7 days, then stop.

**LinkedIn (after the email):**

> Hi [Name], I emailed a short report on how AI agents handle [Company]'s MCP server. Glad to share
> the details here if easier.

**If you could not test (login needed):**

> Hi [Name], I test how AI agents use MCP servers. [Company]'s server needs a login, so I only
> graded the tool descriptions: [grade] / 100, mainly [top Instant Check finding]. With a demo
> account I can run the full agent test and send the report, free. (Reply "no" and I won't follow up.)

## 4. Benchmark post (X, Reddit, LinkedIn)

Fill every `[...]` from `results/bench-*/benchmark.md`. Do not post until the numbers are real.
No company names without written agreement (the file already says "Server 1, docs search A").

> I tested how well AI agents can use [S] public MCP servers.
>
> Method: AI-written realistic tasks ([T] per server, checked by calling the tools), [models],
> [trials] trial(s). Only read-only tools. Fixed rules judge pass/fail; no AI judge.
>
> Results: pass rates from [lowest]% to [highest]% (small samples: signals, not rankings).
> Most common failures: [1], [2], [3], with one short trace example each.
> Rewriting descriptions helped on [k] of [S] servers; on [m] it made things worse, so we said so.
>
> Limits: [tasks] tasks per server, free-tier models, AI-written tasks.
> Free scan for your server: [link]. I built this tool.

Subreddits: check each one's self-promotion rules first. Give the method and the findings; the link last.

## 5. Objections

- **"We tested it ourselves."** Ask which tasks and models; show the confused tool pairs from their trace.
- **"Free tools exist (MCPJam, Arcade evals, Glama, Anthropic's guide)."** They are good. We do the work:
  realistic tasks, several models, root causes, rewritten descriptions, proof on unseen tasks.
- **"Models will improve."** True; clear descriptions still cut steps and tokens, and the monitor catches
  regressions after releases.
- **"No budget."** Free scan; a free audit in return for a testimonial.

## 6. 30-day checkpoint

Targets: benchmark post 5,000 views and 20 replies; 15 founder replies; at least 3 say they would pay;
first paid audit by day 45. If fewer than 3 would pay after about 60 targeted messages, consider moving
the same engine to a nearby need (for example agent security testing for the same buyers). Decide honestly.
