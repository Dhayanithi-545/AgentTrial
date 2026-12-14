---
name: agenttrial-gtm-outreach
description: Go-to-market playbook for selling AgentTrial, a done-for-you MCP agent-usability audit, to early-stage startups with no existing network - choosing and researching targets, writing cold emails, LinkedIn and X messages, Reddit posts, follow-ups, tracking replies, handling objections (including "free tools exist"), pricing tests, cold-email basics, and the 30-day continue-or-pivot decision. Use this skill whenever the user asks about finding clients, outreach, cold email, LinkedIn, Reddit, X posts, the benchmark launch, pricing, competitors in a sales context, first customer, sales calls, or "how do I get users", and whenever drafting any message to a company about their MCP server.
---

# AgentTrial go-to-market

Zero network, zero budget. Strategy: **proof first**. Publish real results, then contact each company with **their own result**. Never send a message without a specific true finding or an honest free-audit offer.

## Principles
- Lead with value: the company's own pass rate and one concrete finding.
- Only real numbers from real runs. No fake testimonials, fake urgency or invented stats.
- Quality findings are not vulnerabilities. Never imply a security problem, never threaten to publish (see `mcp-safe-testing`).
- Respect platforms: follow subreddit rules, no spam, disclose you built the tool, give useful content before any link.
- Claude drafts; the builder reviews and sends personally. Never send automatically.

## Cold-email basics
Say who you are and why you are writing. One-line opt-out ("Reply 'no' and I won't email again") and honor it. Write only to work addresses found publicly for a relevant role. Never use bought lists. Keep volume low and personal.

## Target selection
- Small startups (~5 to 100 people) that shipped a remote MCP server recently, with a commercial product and a reachable founder or CTO.
- Few funded startups have MCP servers yet (one scan of 222 YC companies found none). Build the list by hand: awesome-remote-mcp-servers, the official MCP registry, launch posts on X/LinkedIn/Product Hunt/Hacker News, company changelogs.
- Tiers: (1) open-access servers testable today, (2) needs a free account, (3) OAuth with a free tier.
- Rank by launch recency, number of tools (more tools → more confusion), ability to pay. Verify size yourself.
- Skip health, finance and children-related servers unless the builder approves a descriptions-only review.

## Research before every message (5 minutes)
What the product does, founder/CTO, launch announcement, one detail from their docs. Record in the tracker.

## Message rules
- Subject: score + company ("Agents completed 11 of 25 tasks on [Company]'s MCP server").
- Body under 90 words: what you tested, the result, one specific finding, offer of a free one-page report or full audit on a demo account. One call to action. No pricing in the first message.
- If you could not test without an account, say so plainly.
- Follow up once after 3 days with new information, once after 7 days, then stop.

## Templates
**Cold email:** "Hi [Name], I'm [Name], I test how AI agents handle MCP servers. I ran [Y] realistic tasks against [Company]'s public server with [N] models. [X] passed. Most failures trace to [tools]: [one-line reason]. I attached a one-page report with a suggested rewrite and a re-test. No charge. Happy to run a full audit on your side if useful. (Reply 'no' and I won't follow up.)"

**LinkedIn (after email):** "Hi [Name], I emailed a short report on how AI agents handle [Company]'s MCP server. Glad to share details here if easier."

**X / Reddit benchmark post:** method, sample size, models, trials, median pass rate with range, top 3 failure patterns with short examples, limits. Offer a free scan to anyone who replies. No company names without agreement.

## Tracker
`assets/outreach-tracker.csv`. Update after every action. Review weekly.

## Pricing tests (hypotheses)
Free scan; one-time audit ~$149–299; monitor ~$99–199/month. Ask each founder what they would expect to pay and why. Record answers. One conversation never changes the price.

## Objections
- **"We tested it ourselves"**: show which tasks, models and confused pairs they did not cover.
- **"There are free tools (MCPJam, Arcade evals, Glama scores, Anthropic's guide)"**: agree they are good. We do the work for you: realistic tasks, several models, root causes, rewritten descriptions and error messages, and proof on tasks the fixer never saw. Their engineer's time costs more than the audit.
- **"Models will improve"**: agree; clearer descriptions still cut steps and tokens, and the monitor catches regressions after releases.
- **"No budget"**: free scan; free audit in return for a testimonial.

## 30-day checkpoint
Targets: benchmark post 5,000 views and 20 replies/DMs; 15 founder replies; at least 3 say they would pay; first paid audit by day 45. If fewer than 3 would pay after ~60 targeted messages, recommend pivoting the same engine (e.g. agent security testing for the same buyers) and say so honestly.
