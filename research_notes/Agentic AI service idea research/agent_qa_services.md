# Agent reliability / QA / eval services for startups: solo-developer opportunity (as of 14 Dec 2026)

Scope: four candidate ideas. (A) AgentTrial, MCP tool-use testing and tool-description rewriting. (B) Done-for-you eval/QA service for LLM agent startups. (C) Voice AI agent testing/QA (Vapi, Retell, Bland, LiveKit, ElevenLabs). (D) QA/audit of AI customer-support agents.

Source-quality warning that applies to the whole file: most search hits were vendor blogs, SEO comparison pages and secondary roundups. I could not open Reddit threads, Upwork or Fiverr listing pages directly (Upwork and Fiverr returned HTTP 403; Reddit threads did not surface in search). Where a figure comes from a vendor or a secondary roundup it is labelled. Items marked UNVERIFIED were seen only in a search snippet and not confirmed on the source page.

---

## 1. What 2026 evidence shows founders complaining about agent reliability, evals, voice-agent testing or support-bot errors?

### Takeaway
The complaint is real and widespread in 2026, but the loudest threads are about operational breakage (schema drift, cost blowouts, governance), not "I need someone to build my evals". I found almost no primary founder posts asking to buy QA help; the evidence of pain is strong, the evidence of purchase intent from public threads is weak.

### Cited Findings

General agent reliability (Reddit, via a secondary roundup covering 2 Apr to 5 May 2026; upvote counts approximate, threads not opened by me):
- r/AI_Agents, 13 Apr 2026, "How I finally stopped my AI agents from breaking every time an API changed" (~6 points): "the agent works until one field name changes or one parameter becomes required." — [thread](https://www.reddit.com/r/AI_Agents/comments/1sk5lz7/how_i_finally_stopped_my_ai_agents_from_breaking/) via [DEV roundup](https://dev.to/aeriela_week_b738262c26a5/from-tool-call-bugs-to-budget-blowouts-10-reddit-threads-mapping-the-ai-agent-reality-check-4n70)
- r/AI_Agents, 29 Apr 2026, "Agents vs Workflows" (~30 points): "most production systems are still workflows with a few agentic steps." — [thread](https://www.reddit.com/r/AI_Agents/comments/1syk8dy/agents_vs_workflows/) via [DEV roundup](https://dev.to/aeriela_week_b738262c26a5/from-tool-call-bugs-to-budget-blowouts-10-reddit-threads-mapping-the-ai-agent-reality-check-4n70)
- r/AI_Agents, 2 May 2026, "State of AI Agents in corporates in mid-2026?" (~9 points): "Adoption is real in structured back-office workflows, but far less magical than marketing suggests." — [thread](https://www.reddit.com/r/AI_Agents/comments/1t25omv/state_of_ai_agents_in_corporates_in_mid2026/) via [DEV roundup](https://dev.to/aeriela_week_b738262c26a5/from-tool-call-bugs-to-budget-blowouts-10-reddit-threads-mapping-the-ai-agent-reality-check-4n70)
- r/AI_Agents, 15 Apr 2026, "At what point do AI agents become a governance problem?" (~9 points): "prompts are not a control plane." — [thread](https://www.reddit.com/r/AI_Agents/comments/1sm466u/at_what_point_do_ai_agents_become_a_governance/) via [DEV roundup](https://dev.to/aeriela_week_b738262c26a5/from-tool-call-bugs-to-budget-blowouts-10-reddit-threads-mapping-the-ai-agent-reality-check-4n70)
- r/LocalLLaMA, 5 Apr 2026, "Qwen 3.5 Tool Calling Fixes for Agentic Use" (~52 points): "agent reliability still depends heavily on plumbing". — [thread](https://www.reddit.com/r/LocalLLaMA/comments/1sdhvc5/qwen_35_tool_calling_fixes_for_agentic_use_whats/) via [DEV roundup](https://dev.to/aeriela_week_b738262c26a5/from-tool-call-bugs-to-budget-blowouts-10-reddit-threads-mapping-the-ai-agent-reality-check-4n70)
- Note the low scores: the reliability-specific r/AI_Agents threads in that roundup sit at 5 to 30 points, against ~786 for a cost thread in r/artificial. — [DEV roundup](https://dev.to/aeriela_week_b738262c26a5/from-tool-call-bugs-to-budget-blowouts-10-reddit-threads-mapping-the-ai-agent-reality-check-4n70)
- UNVERIFIED (search snippets of secondary alerts): an r/AI_Agents practitioner argued capability evals have near-zero predictive value for production stability; another thread claimed eight of ten agentic demos never reach production; API schema drift and context loss were said to outrank hallucination as failure causes. — [aiweekly alert 1](https://aiweekly.co/alerts/production-agent-builders-flag-demo-reliability-gap), [aiweekly alert 2](https://aiweekly.co/alerts/ai-agent-demos-hit-80-production-failure-rate), [aiweekly alert 3](https://aiweekly.co/alerts/production-ai-agents-fail-on-infra-not-models)
- UNVERIFIED: a DEV post cites a March 2026 reliability report with a 56.6% aggregate end-to-end success rate; the original report was not located. — [DEV post](https://dev.to/taskconcierge/ai-agents-are-failing-in-production-and-nobody-wants-to-talk-about-it-3ji3)

Voice agents:
- Vapi's own playbook recommends scripted transcript regression tests of 20 to 50 scenarios per workflow, run before every deployment (seen in search summary of the page). — [Vapi playbook](https://vapi.ai/playbook/test)
- Vapi and Retell both tell users to turn every production failure into a test case before the fix ships (search summary). — [Vapi docs](https://docs.vapi.ai/test/run-and-maintain-tests), [Retell guide](https://www.retellai.com/learn/how-to-test-and-release-voice-agent-changes)
- A Vapi support-forum thread titled "major production issue" exists; content not read. — [Vapi support](https://support.vapi.ai/t/33298819/major-production-issue)
- UNVERIFIED, competitor-authored: a DEV post describes a 3 June 2026 Vapi incident with agents dropping calls mid-conversation, reported on X and Reddit. — [DEV post](https://dev.to/alfredo_romero_fc4afdcb68/vapi-outage-proves-platform-risk-why-agencies-are-building-on-hermes-instead-39a5)
- A third-party review says reports across Reddit and Trustpilot mention glitches, failing integrations and features breaking after platform changes on Vapi (search summary; the reviewer is a competitor). — [Quiq review](https://quiq.com/blog/vapi-ai-review/)

Support bots:
- Cursor (Anysphere) support bot "Sam" invented a one-device-per-subscription policy that did not exist, presenting a logout bug as policy; coverage reports subscription cancellations. Date not confirmed in the sources I saw (to my knowledge this incident dates from April 2025, not 2026). — [Fortune](https://fortune.com/article/customer-support-ai-cursor-went-rogue/), [CX Network](https://www.cxnetwork.com/artificial-intelligence/news/chatbot-hallucination-backlash)
- Air Canada (2024 tribunal ruling) was ordered to pay a partial refund after its chatbot described a bereavement-fare policy that did not exist; the airline's "not responsible for the bot" argument was rejected. — [CBS News](https://www.cbsnews.com/news/aircanada-chatbot-discount-customer)
- Commentary in 2026 frames the precedent as "the company owns what its model said" (search summary). — [PYMNTS](https://www.pymnts.com/?p=3911029)

### Inferences
- Pain is documented best for (i) tool/API schema breakage and (ii) voice agents failing in live calls. Both vendors (Vapi, Retell) publishing detailed "how to test" playbooks is indirect evidence that their customers ask for it.
- Public complaints are mostly by engineers describing their own fixes. That audience tends to build rather than buy, which weakens the Reddit-as-sales-channel assumption.
- The best-known support-bot incidents are 2024 and 2025 events being recycled in 2026 content. I found no fresh 2026 small-company support-bot incident.

### Gaps
- No primary Reddit, HN, X or LinkedIn thread was opened and read; all Reddit quotes come from one roundup author's selection and paraphrase. Dates and URLs should be spot-checked before quoting them in a final report.
- No r/SaaS, r/startups or Hacker News thread found in which a founder asks to hire someone for evals/agent QA.
- No 2026 thread found from voice agencies complaining specifically about testing cost or effort.

---

## 2. Are startups paying outsiders for this? What prices? Any solo consultants reporting revenue?

### Takeaway
Yes, money changes hands, but it splits into two very different markets: high-ticket eval engineering sold by named experts and US agencies (thousands to tens of thousands of dollars), and a crowded low end on Upwork/Fiverr ($12 to $60/hour). I found no solo consultant publicly reporting revenue from eval/agent-QA services.

### Cited Findings

High end:
- One US agency guide (SFAI Labs, updated 15 Jul 2026) prices eval engineering at $25K to $45K on a $150K MVP, about 20% to 30% of the build. Sub-lines: test-set authoring $6K to $12K (100 to 200 labelled cases), rubric design $3K to $6K, harness setup $6K to $10K, regression suite $6K to $12K, observability hookup $4K to $8K. Brackets: $5K is a smoke test only; $15K buys an authored test set and one-shot harness. Single vendor blog, self-interested. — [SFAI Labs](https://sfailabs.com/guides/how-much-does-ai-eval-engineering-cost-on-a-fixed-price-mvp)
- Same source: senior AI engineer rate $180 to $220/hour; rubric recalibration $2K to $5K per quarter after launch; model-swap buffer $3K to $6K per swap; in-house equivalent $60K to $100K/year of a $250K to $300K hire. — [SFAI Labs](https://sfailabs.com/guides/how-much-does-ai-eval-engineering-cost-on-a-fixed-price-mvp)
- UNVERIFIED (search snippet): a guide suggests an eval audit as a separate $5K to $15K engagement before a full build. — [SFAI Labs partners guide](https://sfailabs.com/guides/best-ai-evaluation-engineering-partners-for-non-technical-founders)
- Hamel Husain is listed as an independent consultant who has consulted with over 30 companies; the Husain/Shankar "AI Evals for Engineers & PMs" course on Maven claims over 5,000 students (their email-course page says over 2,000); a secondary post cites a 4.7 rating over ~900 reviews. All self-reported. — [Maven course page](https://maven.com/parlance-labs/evals?promoCode=EVALS30), [ai.hamel.dev](https://ai.hamel.dev/eval-course), [Digg post](https://digg.com/tech/ehgoka0t)
- Toptal has a dedicated "Hire LLM Evaluators" page, i.e. a marketplace category exists. — [Toptal](https://www.toptal.com/developers/llm-evaluators)

Low end and marketplaces:
- Upwork has a dedicated "AI Evaluation Engineers" hire page; one profile shown at $12/hour (search summary). — [Upwork](https://www.upwork.com/hire/ai-evaluation-engineers/)
- Upwork job posts seen: "AI/ML Engineer, LLM Training & AI Coding Evaluator" at $30 to $60/hour; "Python developer for AI Model Response Evaluator" at $15 to $25/hour. Several of these are model-training/data-labelling work, not startup agent QA. — [posting 1](https://www.upwork.com/freelance-jobs/apply/Engineer-LLM-Training-Coding-Evaluator_~022093334545301270174/), [posting 2](https://www.upwork.com/jobs/~022061543140557729875)
- Startup-style Upwork posts exist: "AI Agent Evaluation Developer for RAG Document Workflow POC", "QA for a fullstack agentic AI tool", "Senior AI Engineer, Autonomous Agents & LLM Evaluation". Budgets not retrieved. — [posting](https://www.upwork.com/jobs/~022088339481579158019), [posting](https://www.upwork.com/freelance-jobs/apply/for-fullstack-agentic-tool_~022054939971336273012/), [posting](https://www.upwork.com/freelance-jobs/apply/Senior-Engineer-Autonomous-Agents-LLM-Evaluation_~022079593897577202128/)
- Productized fixed-price offers already listed by freelancers: "LLM Evaluation Audit with Golden Set and Detailed Metrics Report", "Production LLM Evaluation System That Catches Failures Before Your Users Do", "a calibrated LLM eval harness with bias audit and CI regression gate", "AI Evals Automation with UI" (Upwork); "LLM Production Readiness Audit", 1 to 2 weeks, contact for pricing (Contra); "I will test and evaluate your llm app, rag pipeline or ai agent" and "I will fix ai agents, debug llm apps, ai evals, llm observability" (Fiverr). Prices and sales counts not retrievable (403). — [Upwork 1](https://www.upwork.com/services/product/development-it-llm-evaluation-audit-with-golden-set-and-detailed-metrics-report-2056846104643210671), [Upwork 2](https://www.upwork.com/services/product/development-it-production-ai-evals-find-failures-build-judges-stop-regressions-in-ci-2054453109273151870), [Upwork 3](https://www.upwork.com/services/product/development-it-a-calibrated-llm-eval-harness-with-bias-audit-and-ci-regression-gate-2053211172901246708), [Contra](https://contra.com/s/vrMeclBs-llm-production-readiness-audit), [Fiverr](https://fiverr.com/abdeldzns/troubleshoot-ai-agents-fix-vibecoded-llm-apps-do-evals-llm-observability)
- Mindrift/Toloka "Freelance Agent Evaluation Engineer": paid per accepted task, up to the equivalent of $50/hour. This is labour for AI labs, not a startup service. — [Toloka job](https://apply.workable.com/toloka-ai/jobs/view/B73CCC9A95.md)
- General freelance LLM rates disagree widely by source: Lemon.io lists mid-level $35/hour and senior median $48/hour; Secondtalent lists $119 to $185/hour for US mid-level; goLance lists $93 to $160/hour for experienced AI consultants. All marketplaces with an interest in the numbers. — [Lemon.io](https://lemon.io/rate-calculator/llm-developers/), [Secondtalent](https://www.secondtalent.com/resources/freelance-llm-developer-hourly-rate-us/), [goLance](https://golance.com/hiring/best-freelance-ai-consultants-hourly-rate)

Hiring signal:
- Scale AI posts "Evals Engineer, Applied AI" at $179,400 to $224,250 plus equity (San Francisco). — [Accel jobs board](https://jobs.accel.com/companies/scale-ai/jobs/72061344-evals-engineer-applied-ai)
- UNVERIFIED (recruiter blog and job-board analysis in search summary): one posting analysis found 61% of AI engineer postings mention evaluations; a recruiter guide claims applied-AI companies hire an evals engineer among the first ten technical staff. — [DEV posting analysis](https://dev.to/gnana_6392e836fd500a957dc/ai-engineer-skills-companies-want-in-2026-3449-posting-analysis-5f9l), [HeroHunt](https://www.herohunt.ai/blog/how-to-recruit-ai-evals-engineers-2026/)

### Inferences
- The $5K to $45K price points are attached to sellers with reputation, US presence or a build contract the eval work rides on. An unknown solo seller in India with no network will be priced against the $12 to $60/hour Upwork band until there is proof (case study, public teardown, open-source artefact).
- Several fixed-price "eval audit / golden set / CI regression gate" gigs already exist on Upwork, Fiverr and Contra. Idea B as a generic offer is not novel; it is a crowded listing category with unknown sell-through.
- The fact that full-time evals engineers cost $180K+ in the US supports a "fractional eval engineer" pitch to seed-stage teams that cannot justify the hire, but I found no direct evidence of startups buying that.

### Gaps
- No solo consultant publicly reporting revenue from eval or agent-QA services was found (Indie Hackers search returned nothing relevant).
- Hamel Husain's course price, course revenue and consulting rates were not found in this run.
- Upwork/Fiverr gig prices, order counts and reviews could not be read (403), so sell-through at the low end is unknown.
- No done-for-you voice QA or support-bot audit freelancer pricing was found.

---

## 3. Competitors and pricing per idea; where is the tool-versus-service gap?

### Takeaway
Tooling is cheap, plentiful and consolidating in every one of the four areas; nobody reviewed sells judgment cheaply. The gap is service (deciding what to test, writing scenarios from real failures, reading transcripts, fixing prompts), not software. Voice has the highest tool prices and the clearest per-platform lock-in gap.

### Cited Findings

General eval/observability tools (B, and partly A):
- Promptfoo: acquisition by OpenAI announced 9 Mar 2026; reported price $86M; stated to remain open source; ~10,800 GitHub stars at the time. Price is from a secondary DEV post. — [DEV post](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i)
- Braintrust: free tier with 1M log spans, Pro $249/month, self-hosting enterprise only; UNVERIFIED: raised $80M Series B at $800M valuation in Feb 2026 (search summary). — [DEV post](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i), [Braintrust alternatives roundup](https://wetheflywheel.com/en/comparisons/braintrust-alternatives/)
- LangSmith: free Developer plan, Plus $39/seat/month (another source says $99/month; conflict unresolved). — [DEV post](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i); contradicted by [DEV comparison](https://dev.to/bean_bean/braintrust-vs-langsmith-is-249mo-worth-it-the-may-2026-math-2i2a)
- Langfuse: UNVERIFIED, acquired by ClickHouse in Jan 2026; Core plan $29; self-hosting free (search summary). — [PostHog comparison](https://posthog.com/blog/best-braintrust-alternatives)
- DeepEval free and open source, Confident AI dashboard $19.99/user/month; Arize Phoenix free self-hosted, Arize cloud from $50/month; Comet Opik free tier, paid from $19/month. — [DEV post](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i)

Voice testing tools (C), from one comparison page updated 10 Dec 2026 (third party, not vendor pricing pages):
- Coval: Starter $100/month (100 simulation minutes), Growth $500/month, Enterprise from $4,500/month; 7-day trial with card. — [Rework comparison](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026)
- Cekura: $0.25 per voice testing minute pay-as-you-go, Startup $500/month, 300 free credits (about 60 minutes), extra seats $30/month. — [Rework comparison](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026)
- Roark: $0.15 per simulated minute plus provider costs, Team $500/month, Enterprise from $4,000/month, $50 credit; supports Vapi, Retell, LiveKit, Pipecat. — [Rework comparison](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026)
- Bluejay: Growth $500/month, Scale $1,000/month, $25 free credits. Hamming: no published price, quote required. Tuner: Builder $39/month, Growth $399/month. Cyara Botium: enterprise, demo-led. — [Rework comparison](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026)
- Platform-native testing: Vapi has built-in Evals and Simulations (only for Vapi-built agents); Retell has a Simulation Testing Suite and AI QA (first 100 minutes free, then $0.10/minute; only Retell-built agents); LiveKit Agents has free text-mode tests in pytest/Vitest with no audio or phone simulation. — [Rework comparison](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026), [Vapi Simulations](https://vapi.ai/blog/vapi-simulations), [Retell test docs](https://docs.retellai.com/test/test-overview)
- Retell notes that testing bills at production rates (text per message, web/phone per minute). — [Retell blog](https://www.retellai.com/blog/voice-agent-testing-pricing)
- Coval raised a $28M Series A (mid-2026, led by Norwest, with Base10, Twilio Ventures, Y Combinator), $31M total; claims 60+ customers including Zoom and Deepgram and ~10x revenue growth year over year, ARR undisclosed. — [The Next Web](https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing), [Fierce Healthcare](https://www.fiercehealthcare.com/ai-and-machine-learning/coval-raises-28m-series-address-ai-voice-agent-reliability-compliance)
- Hamming, Roark (W25) and Cekura are Y Combinator companies; funding amounts not found. — [YC launch page](https://www.ycombinator.com/launches/LW9-hamming-automated-ai-voice-agent-testing), [Cekura blog](https://www.cekura.ai/blogs/hamming-alternative)
- Additional entrants seen: Bug0 (regression testing for Vapi/Retell agents), Future AGI. — [Bug0](https://bug0.com/p/voice-ai-testing), [Future AGI](https://futureagi.substack.com/p/voice-ai-evaluation-infrastructure)

Support-bot QA (D):
- Decagon ships "Simulations" testing/QA that validates behaviour before deployment and on each update. — [Decagon](https://decagon.ai/product/testing-qa)
- Intercom Fin has built-in simulations and reportedly scores thousands of test chats pass/fail before a change ships. — [Fin guide](https://fin.ai/learn/how-to-test-ai-agent-before-deployment), [Zurb Radar](https://radar.zurb.com/article/intercoms-fin-scores-thousands-of-test-chats-passfail-before-a-change-reaches-a-customer)
- Independent QA layers exist: ContextQA (tests Fin from outside, nothing to instrument), Zendesk QA (formerly Klaus), Lorikeet. — [ContextQA](https://contextqa.com/integrations/intercom-fin/), [Lorikeet](https://www.lorikeetcx.ai/articles/ai-qa-simulation-coaching-support-teams-2026)

MCP testing (A):
- No new research was run on A in this pass. The brief's own prior finding (tooling commoditized by MCPJam, Arcade evals, Glama TDQS, Opik; small market) stands unchallenged by anything found here. No source URL collected in this run.

### Inferences
- B: tool cost is near zero (DeepEval, Phoenix, Langfuse self-host, promptfoo are free). A solo seller needs no paid stack, but neither does the buyer; the sale is labour and judgment only.
- C: the cheapest serious voice-testing tiers cluster at $500/month, with a pay-as-you-go floor around $0.15 to $0.25 per test minute. A small agency running 5 to 20 client agents on Vapi/Retell is the buyer least served: too small for $500/month per tool plus setup time, and platform-native tests do not cross platforms. That is a plausible service wedge (scenario writing plus running tests on free credits or text-mode simulation).
- C cost problem for a zero-budget seller: real audio tests cost per-minute telephony/platform fees. Free LLM APIs cover text-mode simulation and transcript grading only; latency, interruption and ASR failures (the voice-specific failures) cannot be tested for free.
- D: the platforms that own the bot (Fin, Decagon, Sierra) also own the test harness, and buyers of those platforms are mostly mid-market and enterprise, outside the stated startup target. The addressable slice for a solo seller is custom/in-house bots and small Fin deployments, where an outside-in "mystery shopper" audit needs no access.
- A: lowest ticket and smallest buyer pool of the four; best kept as a free lead magnet or a module inside B rather than a standalone business.

### Gaps
- Vendor pricing was taken from third-party comparison pages, not the vendors' own pricing pages; figures conflict in places (LangSmith; Roark; Coval Enterprise $4,000 vs $4,500).
- Patronus, Galileo, Maxim, Fixa: no pricing collected.
- No done-for-you voice QA agency or support-bot audit agency with public pricing was found; absence in this search is not proof of absence.
- Sierra's testing tooling: one passing mention only.

---

## 4. Trend into 2027 and risk of absorption by model vendors/platforms

### Takeaway
Demand for reliability work is growing (funding, hiring, vendor playbooks all point the same way), but the tool layer is being absorbed fast: OpenAI bought promptfoo, ClickHouse reportedly bought Langfuse, and Vapi, Retell, Fin and Decagon all ship native simulation. Absorption hurts tool builders more than service sellers.

### Cited Findings
- OpenAI agreed to acquire promptfoo on 9 Mar 2026. — [DEV post](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i)
- OpenAI documents built-in agent evals and trace grading (scoring an agent's end-to-end log of decisions and tool calls). — [OpenAI trace grading](https://developers.openai.com/api/docs/guides/trace-grading), [OpenAI agent evals](https://developers.openai.com/api/docs/guides/agent-evals/)
- UNVERIFIED (secondary SEO sources): OpenAI's Evals platform was deprecated 3 Jun 2026 with shutdown 30 Nov 2026, pointing users to promptfoo. — [qaskills.sh](https://qaskills.sh/blog/openai-agent-evals-complete-guide-2026)
- Anthropic's engineering guidance recommends starting agent evals from 20 to 50 real failure cases with code graders, model graders and human calibration. — [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
- Voice testing is still attracting venture money in mid-2026: Coval $28M Series A, with funds earmarked for sales and solutions-engineering hires. — [The Next Web](https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing)
- Vapi replaced its older Test Suites with Simulations, i.e. platforms are actively investing in native testing. — [Vapi Simulations](https://vapi.ai/blog/vapi-simulations)
- UNVERIFIED: AI engineer postings rose 143% year on year in 2025 (job-board analysis in search summary). — [DEV hiring post](https://dev.to/rishi_kora/ai-engineer-hiring-2026-who-is-hiring-and-what-they-pay-3b03)

### Inferences
- Every vendor's recommended method starts with "collect real failures and write cases". That step is manual, domain-specific and not automated by any tool reviewed; it is the durable part of a service.
- Coval hiring solutions engineers suggests even funded tool vendors need humans to get customers set up, which is indirect evidence for a service gap in voice.
- Absorption risk ranking for a solo seller: A highest (single protocol, features land in MCP clients and registries), D high (platform owns bot and harness), B medium (free tools everywhere, but labour remains), C medium-low for services (cross-platform, audio-specific, platform-native tests are siloed).
- Price pressure will rise: as native simulation becomes free and one-click, buyers will expect a QA service to cost less or to deliver fixes, not reports.

### Gaps
- No market-size figure from a credible primary source for agent evals, voice testing or support-bot QA was found.
- No data on startup churn/death rate among voice agencies (the likely C buyers), which matters for retention.
- OpenAI Evals deprecation dates need confirmation on OpenAI's own changelog.

---

## 5. Which of A to D is strongest for a zero-budget solo builder with free LLM APIs?

### Takeaway
None is a clean win. On the evidence gathered, B narrowed to a niche is the most feasible and C has the best-evidenced pain and budgets but a real cost barrier at zero budget; D targets the wrong buyer size and A stays the weakest. A defensible pick is "C delivered in text mode first" or "B for one vertical", sold as a fixed-price audit with fixes, not as a tool.

### Cited Findings
- Feasibility facts that drive the ranking: free/open eval tooling exists (DeepEval, Phoenix, Opik free tier, Langfuse self-host). — [DEV post](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i)
- LiveKit Agents offers free text-mode tests; Cekura gives 300 free credits (~60 minutes), Roark $50 credit, Bluejay $25, Retell 100 free AI QA minutes. — [Rework comparison](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026)
- Voice testing mid-tier price anchor is $500/month per tool. — [Rework comparison](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026)
- Eval engineering price anchors from a US agency: $5K smoke test, $15K test set plus harness. — [SFAI Labs](https://sfailabs.com/guides/how-much-does-ai-eval-engineering-cost-on-a-fixed-price-mvp)
- Low-end competition anchor: Upwork eval profiles from $12/hour, postings at $15 to $60/hour. — [Upwork](https://www.upwork.com/hire/ai-evaluation-engineers/), [posting](https://www.upwork.com/freelance-jobs/apply/Engineer-LLM-Training-Coding-Evaluator_~022093334545301270174/)
- Fin and Decagon ship native simulation/QA. — [Fin guide](https://fin.ai/learn/how-to-test-ai-agent-before-deployment), [Decagon](https://decagon.ai/product/testing-qa)

### Inferences (critical assessment; these are judgments, not sourced facts)

Ranking, strongest first:

1. C, voice agent QA (conditional first place).
   - For: clearest money signal (Coval $28M, five-plus funded tools, $500/month tiers); failures are audible and embarrassing to the client's client; buyers are identifiable (agencies and startups on Vapi/Retell, findable on LinkedIn/X and in platform communities); platform-native tests are siloed; outside-in testing needs only a phone number or a prompt export.
   - Against: true voice testing costs per-minute money the seller does not have; free credits (~60 to 100 minutes per vendor) run out after one or two audits; text-mode testing misses latency/barge-in/ASR faults; small voice agencies are price-sensitive and churn; five funded competitors will add onboarding services. No primary evidence found of agencies paying freelancers for this.
   - Zero-budget route: text-mode scenario suites plus transcript audits of the client's existing call recordings (client pays call costs), graded with free LLM APIs.

2. B, done-for-you evals (safest, most crowded).
   - For: zero tool cost; matches Python skills; every vendor's method needs manual failure analysis; price anchors up to $15K exist; "fractional eval engineer" is cheaper than a $180K+ hire.
   - Against: generic offer already listed many times on Upwork/Fiverr/Contra; high prices attach to reputation the seller lacks; requires access to private traces and code, which startups rarely grant to an unknown overseas freelancer; buyers who know they need evals are often engineers who do it themselves; buyers who do not know cannot be sold cheaply by cold email.
   - Works only if narrowed (one agent type or one vertical) and led by a public artefact, for example a published teardown of a real open-source agent.

3. D, support-bot audits.
   - For: can be done fully outside-in with zero access and free LLMs (mystery-shopper audit against the public help centre); produces a concrete, shareable deliverable (list of wrong answers) that works as a cold-outreach hook; legal precedent makes the risk easy to explain.
   - Against: Fin/Decagon/Sierra buyers are mostly larger than the target segment and already have native simulation; the buyer is a support lead, not a founder, and budget for an external audit at a small company is unproven; one-off audit, weak recurrence; no 2026 small-company incident or paid example found.
   - Best use: as a lead-generation tactic (send a free five-error audit), not as the core business.

4. A, AgentTrial (weakest).
   - Nothing found in this pass contradicts the prior finding of commoditized tooling and a small market; lowest ticket, highest absorption risk. Keep only as a free tool or a bolt-on to B.

Cross-cutting cautions:
- All four are services sold on trust. Zero network plus cold outreach from an unknown seller is the binding constraint, more than the choice among A to D. Expect a first sale to take proof-of-work given away free.
- Free LLM API tiers have rate limits and data-use terms; running client transcripts through them may breach client confidentiality expectations. This needs checking per provider before selling.
- Realistic early pricing for an unproven seller is likely in the hundreds of dollars per audit, not the $5K+ anchors, until case studies exist. This is my estimate; no source gives pricing for a new solo entrant.

### Gaps
- No evidence found of a solo seller succeeding with any of A to D, so the ranking rests on demand signals and cost structure, not on a proven precedent.
- Conversion rates for cold outreach in this niche are unknown.
- Whether Indian solo freelancers win eval/QA contracts from US/EU startups at above-marketplace rates is not evidenced either way.
- Free-tier terms (rate limits, training on inputs) for the specific LLM APIs the seller would use were not checked.
