# Fix Vibe-Coded Apps Before They Leak

**Build one thing: a fixed-price "launch safety check" for apps that founders built with AI tools like Lovable, Bolt, Replit or Cursor.** An agent reads the app's code and database rules, tests whether one user can see another user's data, writes the fixes, re-tests, and explains the result in plain English. Of the eight ideas compared here, this is the only one that has all three things a zero-network seller needs at once. First, the pain is real, recent and large: a November 2026 study found **24,664 Lovable apps whose database returned records without any login** ([Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study)). Second, people already pay: small sellers publish audits at **$99 to $499**, and the median fixed budget on recent Upwork "Lovable" jobs was **$500** ([DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)). Third, you can show proof before a sale using your own deliberately broken demo app, so you never have to touch a stranger's data. The fallback is a "security answer pack" for small B2B startups stuck on customer security questionnaires. Be clear about the limits. No idea can be 200% or even 100% certain. The field is crowded, the platforms are fixing the easiest problems themselves, and most owners of exposed apps do nothing even when told. Most importantly, **no first-hand Reddit or X buyer quotes could be retrieved** for this research. So treat the pick as a strong hypothesis. A two-week, near-zero-cost demand test (described below) can turn it into evidence before you commit three months.

## Eight words you need before reading further

This report uses a few technical words. Here they are in plain English.

| Word | Plain meaning |
|---|---|
| Agentic system / agent | A program that uses an AI model to plan steps, use tools (read files, run tests, call APIs) and check its own work, instead of answering one question. |
| Vibe-coded app | An app built mostly by describing it to an AI tool (Lovable, Bolt, v0, Replit, Cursor) rather than by writing code by hand. |
| Supabase | A popular hosted database many of these apps use. |
| RLS (row-level security) | The database rules that decide which user may read which rows. If RLS is off or wrong, anyone can read everyone's data. |
| Proof-first outreach | Sending a prospect a real, useful result (a teardown, a finding, a demo) before asking for money. |
| MCP | Model Context Protocol, a standard way to give AI agents tools. This was the basis of the earlier "AgentTrial" idea. |
| Eval | A repeatable test that checks whether an AI feature gives good answers. |
| Kill criteria | Numbers you set in advance. If you miss them, you stop or switch, instead of hoping. |

## Eight ideas scored: only one combines pain, payers and safe public proof

Each idea was scored 1 (bad) to 5 (good) on seven tests. For "competition", 5 means little competition. Pain and willingness to pay count double in the weighted total, because without them nothing else matters. Scores are my judgment from the evidence; the reasons and sources follow the table.

| Idea | Pain | Pays? | Reach (zero network) | Competition (5 = little) | Solo on free tiers | Lasts 2-6 months | Proof from public data | Weighted total (max 45) |
|---|---|---|---|---|---|---|---|---|
| **1. Vibe-coded app launch safety check (top pick)** | 5 | 4 | 4 | 2 | 3 | 3 | 3 | **33** |
| **2. Security questionnaire answer pack (fallback)** | 4 | 3 | 2 | 3 | 2 | 4 | 2 | **27** |
| 3. Done-for-you evals for one agent type | 4 | 3 | 2 | 2 | 3 | 3 | 2 | 26 |
| 4. Voice AI agent testing (text mode) | 4 | 3 | 3 | 2 | 2 | 3 | 2 | 26 |
| 5. Agent-readiness fixes (API docs, OpenAPI, MCP server) | 2 | 1 | 4 | 3 | 4 | 4 | 5 | 26 |
| 6. Outbound account research briefs | 3 | 2 | 3 | 1 | 3 | 2 | 5 | 24 |
| 7. AI visibility audit (AEO/GEO, "why doesn't ChatGPT recommend us") | 3 | 3 | 3 | 1 | 2 | 2 | 4 | 24 |
| 8. AgentTrial (MCP agent testing) | 2 | 1 | 3 | 1 | 5 | 1 | 4 | 20 |

### Why the top pick wins

The vibe-coded app problem has the freshest and hardest evidence. The Crissy Field and Handelsblatt study looked at **159,041 Lovable projects**. Of these, 34,545 used Supabase, 24,664 returned records without login, and **7,403 exposed tables that held email addresses** ([Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study)). The authors warn this is not a confirmed leak rate, and some tables may be public on purpose. Still, it is not a one-off. UpGuard separately found **16,326 Supabase databases with readable tables**, and personal data in 55.8% of them ([TechCrunch](https://techcrunch.com/2026/09/25/some-supabase-customers-are-publicly-exposing-reams-of-peoples-data-to-the-web/)). Lovable's answer was that the cause is RLS that is missing or wrong, which it treats as the user's job ([Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study)). That puts the responsibility, and the fear, on the founder.

Money already moves. Published entry offers sit at $99 and $299 ([DEV: solobillions](https://dev.to/solobillions/we-ranked-1-for-vibe-coding-security-scanners-now-were-offering-99-audits-5em3)), $199 to $1,499 ([Valletta](https://vallettasoftware.com/vibe-coding-cleanup)), $399 ([Acefina](https://acefina.com/vibe-coding-cleanup)) and $499 ([Triple Minds](https://tripleminds.co/ai/vibe-coding-cleanup-services/)). One Upwork job for a "Lovable and Supabase security review" at **$1,500 drew more than 50 proposals in three days** ([DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)). That shows both demand and crowding. The gap that matters for you is price. Full agency rescues cost $10,000 to $15,000, while a typical non-technical founder has under $2,000 ([DEV: rentierdigital](https://dev.to/rentierdigital/vibe-code-rescue-is-the-next-goldrush-dont-mine-it-sell-picks-and-shovels-1kbn)). A low-cost seller in India fits that gap.

Buyers gather in public places. r/vibecoding has about **370,000 members** ([Space Station Labs](https://spacestationlabs.ai/subreddits/vibecoding)) and Lovable's Discord has 160,000+ ([Lovable](https://lovable.dev/discord)). The work also fits your skills: Python, small repos and hosted AI models. Competitor price tiers are defined at under 5,000 lines of code, which is small enough for free-tier models to read in chunks ([Valletta](https://vallettasoftware.com/vibe-coding-cleanup)).

### Why the others lose

**AgentTrial (MCP agent testing) scores lowest.** The testing tools around it are being given away or bought up. OpenAI agreed to buy promptfoo in March 2026, and free tools like DeepEval and Phoenix cover the basics ([DEV](https://dev.to/nebulagg/top-5-ai-agent-eval-tools-after-promptfoos-exit-576i)). The buyer pool is tiny: a scan of 222 recent YC companies found **zero had shipped an MCP server** ([Agent Native newsletter](https://buttondown.com/agentnative/archive/we-scored-222-yc-companies-for-agent-readiness-0)). It is better kept as a free side tool than as a business.

**Done-for-you evals** has real pain. In one survey, 49% of organisations said an AI feature that passed internal tests later caused a customer-visible problem ([VentureBeat](https://venturebeat.com/ai/the-agent-evaluation-gap-enterprise-ai-organizations-have-a-reality-alignment-problem-not-a-coverage-problem-and-most-are-shipping-to-production-anyway)). But that survey covered firms with 100+ staff. High prices ($5,000 to $45,000) attach to sellers with reputations ([SFAI Labs](https://sfailabs.com/guides/how-much-does-ai-eval-engineering-cost-on-a-fixed-price-mvp)). Unknown sellers face Upwork profiles from $12 an hour ([Upwork](https://www.upwork.com/hire/ai-evaluation-engineers/)). The work needs private logs that startups rarely give a stranger. Buyers are engineers who often do it themselves.

**Voice agent testing** has funded demand. Coval raised a $28M Series A ([The Next Web](https://thenextweb.com/news/coval-28m-series-a-voice-ai-testing)), and serious tools cluster at $500 a month ([Rework](https://resources.rework.com/tools/ai-data-infra/best-voice-agent-testing-tools-2026)). But real voice tests cost money per minute. Retell bills testing at production rates ([Retell](https://www.retellai.com/blog/voice-agent-testing-pricing)). Free credits run out after one or two audits, and text-only tests miss the voice-specific failures.

**Agent-readiness fixes** have the best proof story but no proof of payment. Cloudflare gives the score and fix prompts away free ([Cloudflare](https://blog.cloudflare.com/agent-readiness/)), and no published price for a human audit was found.

**Outbound research briefs** can be fully shown from public data, but buyers can do it themselves with Clay's free tier ([Clay](https://www.clay.com/blog/clay-pricing-memo-internal)). Using cold email to sell cold-email help also looks weak.

**AI visibility audits (AEO/GEO)** sell, but buyers distrust the category. In an SEJ survey, **57% doubted the numbers or could not link them to revenue, while only 7% objected to price** ([Search Engine Journal](https://searchenginejournal.com/the-geo-trust-gap-seos-want-the-data-but-not-the-platforms-selling-it/585161)). AI answers rarely repeat the same brand list twice ([Search Engine Land](https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076)), and API results overlap only 21% to 32% with what users see in the apps ([AirOps](https://www.airops.com/glossary/ui-vs-api-tracking)). A cheap seller cannot fix a trust problem by being cheap.

## The top pick in detail: a $149 launch safety check that ends in fixes

### The exact problem

A founder with no security background builds an app with an AI tool and connects it to Supabase or Firebase. The app works, so they launch. But the database rules are missing or wrong. Any visitor can read other users' emails, messages or payments. Secret API keys may also sit in the code that every browser downloads. The platform's built-in scan helps, but Lovable's own docs say its checks **cannot guarantee an app is secure or replace a full security review**. Founders can still click "publish anyway" past critical findings ([Lovable docs](https://docs.lovable.dev/features/security-view)). Scanners also tend to check whether a rule exists, not whether it actually blocks access ([Superblocks](https://www.superblocks.com/blog/lovable-rls-breach)). "RLS on" is not the same as "RLS right."

### The exact solution

Sell a fixed-scope service called something like "Launch Safety Check." The founder gives you three things: read access to the code (most tools export to GitHub), a staging copy of their project, and a signed one-page permission and scope note. Within 48 to 72 hours they get four things back: a plain-English report, a short screen-recorded video, fixes as a pull request (a reviewable change on a separate branch), and a re-test showing the fixes work.

Do not sell "a scanner." At least a dozen exist, and they are priced from free to about $49 a month ([Justin McKelvey](https://justinmckelvey.com/blog/best-security-scanners-for-vibe-coded-apps)). Your value is the part scanners skip: testing with two real accounts, fixing, re-testing and explaining.

### What the agentic system does

The agent is a Python pipeline with a human (you) approving each stage. Step one is intake. It checks that the signed permission exists and records the scope. Step two is a static pass. Ordinary tools look for secrets in the code, outdated packages, and database rule files. Step three is AI review. The agent reads the database rules, login logic, server functions, payment webhooks and any AI endpoints in small chunks. It flags problems such as missing rules, rules that let any logged-in user read everything, secret keys in the browser code, and AI endpoints with no spending cap.

Step four is the key test. On the client's own staging project, the agent creates two test users. It then tries to make user A read, change or delete user B's data, and records what succeeds. Step five writes the fixes as a pull request. Step six re-runs the same two-user test to prove the fix. Step seven writes the report and a script for your video.

Free AI model limits change often, so build a small "router" that can switch between providers. As of September 2026 one comparison listed Groq at about 30 requests per minute and 1,000 per day, and OpenRouter's free models at 50 per day ([OpenRouter](https://openrouter.ai/blog/tutorials/free-llm-apis-compared/)). Later reports said several free tiers had been cut ([We The Flywheel](https://wetheflywheel.com/en/ai-model-access/free-llm-api-tiers/)). One audit should need a few hundred calls at most, so free tiers can handle a few audits a day.

Your 7GB laptop cannot run useful local AI models. It does not need to, because the models run in the cloud. Avoid running a full local Supabase stack in Docker; test against the client's staging project instead.

Over time, widen the checks beyond the one headline problem, because platforms are fixing it. Supabase now keeps new tables private by default; this was enforced on all existing projects for new tables from **30 October 2026** ([Supabase changelog](https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically)). Lovable added automatic checks when you publish on 8 December 2026 ([Lovable blog](https://lovable.dev/blog/redesigned-security-view)). The checks that will last longer are these: login and permission logic that passes simple checks but is still wrong, secrets in browser code, AI endpoints with no cost limit, payment webhook flaws, no backups, and apps built on Bolt, v0, Replit or Cursor, which do not get Lovable's built-in gate. This list is my judgment, based on what scanners and pentests are reported to miss ([DEV: solobillions](https://dev.to/solobillions/lovable-just-added-ai-pentesting-heres-what-it-means-for-every-other-vibe-coder-27ka)).

### Who buys and where they are

Do not target every exposed app. When one researcher emailed 9,889 owners of insecure apps, **only about 2.3% had fixed the problem a month later** ([SamurEye, citing MrBruh](https://mysamureye.com/vibe-coded-breaches/)). Most hobby apps will never pay.

Your buyer is the minority who have something to lose. That means a founder with real users or revenue, a founder about to launch publicly, or a founder about to raise money or sign a business customer. Find them where they show their work: r/vibecoding (about 60% of new posts are held by the spam filter, and new accounts are filtered most ([Space Station Labs](https://spacestationlabs.ai/subreddits/vibecoding))), r/lovable and r/Supabase, Lovable's Discord, "just launched" posts on X and Product Hunt, and LinkedIn founders who mention building with these tools.

### Pricing to test

Published prices from small sellers cluster at $99 to $499 ([DEV: solobillions](https://dev.to/solobillions/we-ranked-1-for-vibe-coding-security-scanners-now-were-offering-99-audits-5em3); [Acefina](https://acefina.com/vibe-coding-cleanup)). As an unknown seller, start low and raise prices as testimonials arrive. The prices below are what I suggest testing, not proven numbers.

| Offer | Price to test | What is included | Purpose |
|---|---|---|---|
| Free mini-check (opt-in only) | $0, first 5-10 founders | 15-minute check of what the live app sends to any browser, plus the two-user test on staging if they grant access | Testimonials, case studies, learning |
| Founding-customer safety check | $49 (first 5 paid slots) | Full report and video, fix suggestions | The demand test: does anyone pay at all? |
| Launch Safety Check | $149 | Report, video, two-user test, prioritized fixes | Main entry product |
| Check + Fix | $399 | All of the above plus fix pull request and re-test; $149 credited if they upgrade within 30 days | Where real margin is |
| Ship Safely plan | $79/month per app | Re-test after major changes, key-leak and package checks, monthly plain-English note | Recurring revenue, only for apps with paying users |

Copy two proven trust tricks from competitors: credit the audit fee toward fixes ([Acefina](https://acefina.com/vibe-coding-cleanup)), and make it "free if we find fewer than N real issues" ([DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)). A "no fit, no fee" guarantee costs nothing and replaces the references you do not yet have ([Negodiuk AI](https://negodiuk-ai.pages.dev/blog/what-2500-ai-audit-buys)).

## A 30-day plan that tests demand before building much

The big idea is to sell before you build the full agent. The first two weeks are a cheap demand test. The full agent is only worth finishing if people respond.

### The 1-2 week demand test that fills the evidence gap

The biggest missing piece is direct buyer evidence: founders saying, in their own words, "I need this and would pay." Close that gap in two ways.

First, collect evidence by hand. Spend 30 minutes a day reading r/vibecoding, r/lovable, r/Supabase, r/SaaS and X, searching for phrases like "is my app secure," "RLS," "got hacked," "before launch" and "need a developer to review." Save at least 20 real posts with links and dates. This is the step the research could not do automatically, because Reddit and X could not be fetched.

Second, ask for money early. Build your own small app on Supabase with broken rules on purpose. Record a 3-minute video showing user A reading user B's data, then the fix, then the re-test. Because it is your own app and your own fake data, this proof is legal and safe. Put the video and a "5 founding slots at $49" offer on a one-page site. Host it on Cloudflare Pages or Render, not Vercel's free Hobby plan, which forbids commercial use ([Vercel docs](https://vercel.com/docs/plans/hobby)). A paid pre-order is far stronger evidence than a "sounds cool" reply.

Then judge the result on day 14 using the gate in the kill-criteria table further below.

### The 30-day calendar

| Week | Build (about 4-5 hours/day) | Sell and prove (about 3-4 hours/day) | Numbers to hit by end of week |
|---|---|---|---|
| 1 | Broken demo app; video; one-page site with opt-in form. Agent v0: intake checklist, secret scan, AI review of database rules. | Start payment setup on day 1, because KYC can take days: PayPal works for individuals, plus a bank-transfer collector such as Wise, Payoneer or Skydo ([Skydo](https://www.skydo.com/compare/stripe-alternatives)). Warm up a Reddit account by answering questions with no links. Start the 20-post evidence log. | Site live; 10 helpful Reddit/Discord answers; 30 LinkedIn connects; 10 evidence posts saved |
| 2 | Agent v1: two-user permission test on staging; report generator. | Run 3-5 free opt-in checks. Send 10 proof-first messages a day (X replies, LinkedIn after a connection is accepted, a few cold emails). Offer the $49 founding slots. | 60+ targeted messages sent; 10+ opt-in requests; 2+ paid pre-orders (**demand-test gate, day 14**) |
| 3 | Agent v2: fix pull request, re-test, provider router for free-tier limits. | Turn 2 free checks into anonymous case studies (with written permission). Post one teardown of your own demo app in a showcase thread where rules allow. Raise price to $149 for new buyers. | 3 completed checks; 1 public case study; 100 total messages |
| 4 | Clean up the report template; time each audit. | Public launch: r/SideProject, the r/vibecoding weekly showcase thread, X thread, LinkedIn post with the before/after video. | 150 total targeted messages; first paid $149 or $399 job; **30-day review** |

After day 30, keep up 5 to 10 proof-first messages per working day for weeks 5 to 12, which is roughly 200 to 400 touches in total. This volume comes from the GTM research, which found that targeting matters more than volume ([Indie Hackers](https://www.indiehackers.com/post/i-doubled-my-outreach-volume-for-30-days-and-revenue-didnt-move-214-replies-later-i-found-the-real-bottleneck-47218173b0)).

### How to write messages that get replies

Generic cold email is weak in 2026. Instantly reports an average reply rate of 3.43% ([Instantly](https://instantly.ai/blog/cold-email-reply-rate-benchmarks/?lng=en)), and Smartlead puts the median sender at 0.74% ([Smartlead](https://www.smartlead.ai/benchmarks)). Specific messages do far better. In one small founder test, adding one line about the prospect raised replies from **1.1% to 8.3%** ([Indie Hackers](https://www.indiehackers.com/post/the-one-line-a-b-test-that-7xd-my-cold-outreach-reply-rate-no-fancy-tools-needed-a199610893)). In the best similar case found, 43 cold emails produced 17 replies and one $230/month client ([Indie Hackers](https://www.indiehackers.com/post/i-sent-43-cold-emails-with-my-own-tool-17-replied-1-paid-here-s-the-unofficial-launch-329774e623)). So send fewer, better messages: name their app, link your demo video, and offer a free check only if they opt in.

LinkedIn free accounts allow about 100 connection requests a week ([PhantomBuster](https://phantombuster.com/blog/social-selling/linkedin-connection-request-limit/)). Send connection requests without notes, then message after acceptance. Hunter's free plan gives 50 email lookups a month ([Hunter](https://help.hunter.io/en/articles/11060999-hunter-s-free-plan)), which is enough for this pace. For cold email at any real volume, every guide assumes your own domain with proper sender setup and a slow warm-up of 5 to 10 emails a day at first ([Unify](https://unifygtm.com/explore/cold-email-domain-infrastructure-2026)). That small domain cost is the one expense that is hard to avoid if email becomes a main channel. Until then, lead with Reddit, X and LinkedIn.

## Legal lines a seller in India must not cross

This section matters more than any other, because the most persuasive pitch ("look, I can see your users' data") is also the most dangerous one. Nothing here is legal advice.

India's IT Act Section 43 creates civil liability for accessing a computer system without permission, **whatever your intent**. Section 66 makes the same acts criminal when done dishonestly. India has no safe harbour for good-faith security research ([IJLRA](https://www.ijlra.com/uploads/1794661306_VEENAVARDHANI_S.pdf)). The US Justice Department says it will not charge good-faith research, but research used to pressure owners is not good faith. That policy also does not stop civil lawsuits ([DOJ Justice Manual](https://www.justice.gov/jm/jm-9-48000-computer-fraud)). The UK's Computer Misuse Act has no good-faith exception at all ([Rapid7](https://www.rapid7.com/blog/post/2021/08/12/reforming-the-uks-computer-misuse-act/)). The research teams behind the big scans did make read-only requests to databases ([The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/)). But they are funded security firms, not a solo seller with a sales motive. Do not copy them.

So follow simple rules. You may look at what a live site sends to every visitor's browser, and note that a secret key appears there, without ever using it. You must never send your own requests to someone else's database, even "read-only" and even with the public key. Never save or screenshot anyone's personal data. Never log in as another user. Never write anything that sounds like "pay me or I publish." If you see a problem on a stranger's app, send a short private note explaining how they can check it themselves with Supabase's free Security Advisor and how to fix it, with no price attached. Never name a vulnerable app in public. Do every active test only after written permission, on the client's own staging project. Every client signs a one-page scope, permission and limitation-of-liability note. Never call your work a "pentest" or say you are "certified."

There is also a data problem with free AI tiers. Under Google's terms, for unpaid Gemini use Google may use what you send to improve its products, and it advises against sending confidential information. A Cloud project with billing turned on counts as paid even when usage costs nothing ([Gemini API terms](https://ai.google.dev/gemini/terms)). Groq lets every customer turn on zero data retention ([Groq](https://console.groq.com/docs/your-data)). Several free OpenRouter models run on providers that may train on prompts ([TrueFoundry](https://www.truefoundry.com/blog/openrouter-free-models-whats-actually-free-and-what-it-costs-you)). So remove secrets and personal data before analysis, get the client's written consent naming the AI provider, and use a no-training setting. Once the first payment arrives, spend part of it on a paid key. "Zero budget" is the weakest part of this plan, and it is better to admit that now.

Two last rules cover selling and money. Cold B2B email is legal in the US if you identify yourself honestly and honour opt-outs. In the EU it usually rests on "legitimate interest," and Germany is stricter, so skip German prospects ([Rework](https://resources.rework.com/libraries/outbound-prospecting/cold-outreach-laws-explained)). For payments, Stripe is invite-only in India ([Stripe](https://support.stripe.com/questions/moving-to-invite-only-in-india)). PayPal charges 4.40% plus a fixed fee for international commercial payments ([PayPal India](https://PayPal.com/in/webapps/mpp/merchant-fees)). Exported services are zero-rated for GST, and registration is generally not needed below Rs 20 lakh turnover ([Xflow](https://www.xflowpay.com/blog/gst-for-freelancers)). Confirm tax details with a CA once money arrives.

## The fallback: a security answer pack for startups stuck in deals

Switch to this idea if the top pick fails its kill gates. The most likely reason it would fail is that vibe-coded app owners do not have the money or the motivation to pay. The fallback aims at founders who have both.

**The exact problem.** A small B2B startup is about to close a deal with a bigger customer. Late in the process, the customer sends a security questionnaire of **100 to 300 questions, often as an Excel file** ([Hacker News](https://news.ycombinator.com/item?id=50439770)). Getting SOC 2, a formal security certificate, costs around $15,000 to $20,000 or more, according to founders on Hacker News. Even certified companies say "the requests never stop" ([Hacker News](https://news.ycombinator.com/item?id=48145524)). Tools exist, but they start at **$500 a month** ([Wolfia](https://wolfia.com/blog/securitypal-ai-reviews-pricing-alternatives)) or $833 a month ([AutoRFP.ai](https://autorfp.ai/blog/best-ai-agent-for-security-questionnaires)), and they are built for teams handling 200+ questionnaires a year. That is far too much for a startup that gets five.

**The exact solution.** An agent builds an "answer bank" from the founder's real policies and public pages. It pre-fills a CAIQ v4, which is a standard free security questionnaire that HN commenters recommend completing once ([Hacker News](https://news.ycombinator.com/item?id=48145524)). It also drafts a public security page. When a new questionnaire arrives, the agent drafts every answer from the bank. It clearly flags any question the founder cannot truthfully answer yet, and the founder approves every answer. The agent never invents a security control.

**Proof from public data.** You can send a "gap report" before any sale. Read the prospect's public privacy, security and docs pages, then list the common enterprise questions their site cannot answer yet.

**Buyers and price.** Target seed to Series A B2B SaaS founders selling to mid-sized companies. You can find them on LinkedIn and Hacker News. Test $300 to $600 for an answer pack, then a per-questionnaire fee. This price is my inference from the alternatives: consultants at $50 to $200 an hour ([Fiverr](https://fiverr.com/resources/guides/costs/cybersecurity-data-protection-expert)) and tools from $500 a month.

**Why it is only the fallback.** The buyer has to be found during the few weeks a questionnaire is open. A founder poll about this pain on HN drew one comment ([Hacker News](https://news.ycombinator.com/item?id=50439770)). An unknown seller from India answering security questions has an obvious trust problem. The work also needs sensitive data, so free AI tiers that train on inputs are ruled out. The good news is that it reuses what the top pick teaches you. A launch safety check produces exactly the security facts an answer pack needs, so the two can later become one ladder.

## Risks, kill numbers and honest confidence

### What could go wrong

The biggest structural risk is absorption: platforms are fixing the headline problem by default. Supabase changed its defaults in October 2026 and Lovable added publish-time checks in December 2026. The narrow "your table is readable" pitch may have a shelf life of perhaps 6 to 12 months for new apps. That is my judgment, which is why the offer must widen to general production readiness and to other platforms.

The second risk is crowding. Many sellers already offer $99 to $499 audits with free scanners as bait, so price alone will not set you apart.

The third risk is buyer quality. The 2.3% fix rate means most exposed owners will ignore you.

The fourth is trust. Founders on Hacker News said companies hesitate to rely on one-person vendors and ask "what happens if you get knocked down by a bus?" ([Hacker News](https://news.ycombinator.com/item?id=46041165)). A one-off deliverable the buyer keeps, such as a report and a merged fix, avoids that worry better than an ongoing hosted service does.

The fifth is timing. Solo founders' time to first paying customer ranges widely in public stories, from 45 days ([Indie Hackers](https://www.indiehackers.com/post/45-days-from-idea-to-first-paying-customer-b2b-saas-d9bbb2aac8)) to 826 days ([Indie Hackers](https://www.indiehackers.com/post/my-first-saas-took-826-days-to-get-a-paying-customer-my-second-took-61-the-difference-wasnt-the-product-d96f411c7c)). People who never got there mostly do not post, so even that range is too optimistic.

### Kill criteria

| Checkpoint | Continue if | Adjust if | Stop and switch to the fallback if |
|---|---|---|---|
| Day 14 (demand test) | 10+ opt-in requests and 2+ paid pre-orders | 5-9 opt-ins or 1 pre-order: change message or channel, run one more week | Fewer than 5 opt-ins and 0 pre-orders |
| Day 30 | 150 targeted messages sent with a reply rate of 5% or more, and 1+ paid job | Reply rate 3-5%: tighten targeting | Reply rate under 3% after 150 targeted sends (a common sign the offer or segment is wrong ([Apollo](https://www.apollo.io/insights/what-is-a-good-benchmark-for-reply-rates-in-cold-outreach))) |
| After 10 completed free checks | At least 1 paid sale | - | 0 paid sales at any price |
| After 5 paid jobs | Effective rate above $10/hour | $5-10/hour: raise prices or cut scope | Under $5/hour |
| Day 90 | 1 in 5 paying clients accepts a monthly plan, or 3+ paid jobs a month | - | Platforms ship a default-on blocking gate with verified auto-fix across Lovable, Bolt and Replit |

### Confidence levels

These are my honest judgments, not measured probabilities.

| Claim | Confidence | Why |
|---|---|---|
| The problem is real and large right now | High (about 90%) | Several independent scans across 2025-2026, plus platform responses |
| Some founders pay $99-$500 for this | Medium-high (about 70%) | Many published prices and Upwork budgets, but no seller has shown verified sales volume |
| You can build a working v1 agent in 3 weeks on free tiers | Medium-high (about 70%) | Small repos and simple checks; free-tier limits and data terms are the friction |
| You get a first paying customer within 60-90 days | Low-medium (about 30-40%) | No network, crowded field, slow trust-building in communities, 2.3% fix-rate signal |
| The narrow RLS pitch still works 6 months from now | Medium-low | Supabase and Lovable defaults are closing it; the broader offer is more durable |
| The fallback beats the top pick | Low (about 25%) | Better-funded buyers, but harder timing and credibility |

### What evidence is still missing

No first-hand Reddit, X or Discord posts from founders asking to hire this help could be retrieved, because those sites blocked automated access. No solo seller has publicly shown verified revenue from vibe-coded app audits; every price comes from sellers' own marketing. No source measures how many free audits turn into paid ones. No one has measured whether exposure rates fell after Supabase's October 2026 change. It is also unclear how many non-technical founders connect their app to GitHub, which affects how easy intake will be. The 14-day test above is designed to answer the first and third questions with your own data, at almost no cost.

## Conclusion

The research changes the question. It is not "which idea is guaranteed?" No idea is. It is "which idea lets a stranger with no network prove value before anyone trusts them?" The vibe-coded safety check wins on that test because the proof can be your own broken app, which is safe, legal and convincing in a 3-minute video. Agent testing, evals, voice QA and AI visibility all need either the buyer's private data or a reputation you do not have yet. AgentTrial's own story is a warning: a technically neat tool for a market of builders who build their own tools.

Hold the plan loosely. The real asset you are building over the next 90 days is not this one service. It is a repeatable habit: find a fresh, public, AI-caused failure, show the fix on your own copy, and sell the fix to the few who have something to lose. Platforms are closing the current gap, and they will keep opening new ones as more non-technical people ship software. If the day-14 and day-30 numbers fail, that habit carries straight over to the fallback and to the next gap.
