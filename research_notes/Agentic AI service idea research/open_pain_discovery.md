# Open Pain Discovery: What Startups, Small Businesses and Creators Pay (or Beg) to Have Solved with Agentic Systems, Late 2026

Research date: 2026-12-14. Seller profile assumed throughout: solo, India, Python, zero budget, zero network, free LLM tiers, outbound via LinkedIn/Reddit/X/cold email.

Read this first (evidence quality):
- Reddit threads, Indie Hackers posts, Upwork research pages and the LangChain survey page could NOT be opened directly (search returned no Reddit threads; Indie Hackers and Upwork returned HTTP 403; LangChain refused the connection). Anything from those sources below is from search-result snippets only and is marked "snippet only".
- First-hand "I'd pay for an agent that..." quotes with a stated price were essentially not found. Most demand evidence is (a) hard data on a problem's size, (b) vendors describing the pain, or (c) forum complaints without a willingness-to-pay statement.
- A large share of sources are vendors selling the cure. Each is flagged.
- Several sources are from H1 2026, not July-December. Dates are given per item.

## Key Question 1: What do "what would you pay for / what are you struggling with" threads say (Reddit, HN, X, Indie Hackers, Shopify community)?

### Takeaway
Direct willingness-to-pay statements were not found; what the reachable threads show is specific operational pain (Shopify refund/shipping edge cases, bulk catalog edits, AI-recommendation invisibility) and a strong buyer distrust of one-person vendors. The one secondary summary of Reddit sentiment says money goes to narrow, boring outcomes and that distribution beats build quality.

### Cited Findings
- Shopify Community thread "What's the one Shopify pain that makes you want to scream?" (started 2026-04-21). User lumine (2026-04-22): "There's no clean way to replay one exact cart state against carrier rates." / "Support eats hours per week trying to reproduce." / "Merchants end up over or under-refunding and it shows up in chargebacks a month later." Lumine says existing shipping/returns apps "work one layer up" and miss edge cases. — [Shopify Community](https://community.shopify.com/t/whats-the-one-shopify-pain-that-makes-you-want-to-scream/614004)
- Same thread, Moss_Mercury (2026-04-27): "When a simple change across a lot of products turns into a whole project." — [Shopify Community](https://community.shopify.com/t/whats-the-one-shopify-pain-that-makes-you-want-to-scream/614004)
- Same thread, Rahul-FoundGPT (2026-04-23): "why doesn't my store show up when I ask ChatGPT for recommendations?" and a claim that merchants spend "3-5 hours a week manually testing their products in different AI tools". This poster appears to be a vendor (name includes a product); the hours figure is his estimate, not a merchant's. No post in the thread states a price anyone would pay. — [Shopify Community](https://community.shopify.com/t/whats-the-one-shopify-pain-that-makes-you-want-to-scream/614004)
- Shopify chargebacks (search snippets of Shopify Community threads, not opened): merchants report winning only ~20% of disputes despite evidence, chargeback fees of $15-25, and one 2026 post describes a 30% payout reserve after a chargeback rate above 1%. — [Shopify Community: losing all chargeback disputes](https://community.shopify.com/t/why-are-we-losing-all-chargeback-disputes-even-with-good-customer-service/187858); [Shopify Community: automatic suspensions](https://community.shopify.com/t/automatic-suspensions-based-on-unresolved-chargebacks-are-unfair-to-merchants/592780)
- Ask HN "What work problems would your company pay to solve?" (HN item 46041165; exact date not captured). Concrete answers were few. nrhrjrjrjtntbt: company buys AWS, GCP, Splunk, Slack, Databricks and teams build the integrations by hand. Several commenters (raw_anon_1111, ensocode, p0d) say companies will not trust critical work to a one-person vendor; one required a self-hosted version plus code escrow; customers ask "What happens if you get knocked down by a bus?" — [Hacker News](https://news.ycombinator.com/item?id=46041165)
- Ask HN "What are you working on? (February 2026)" includes a builder's problem statement on agents with email/Slack access: "Nothing stops Email A's content from leaking to the wrong recipient, or PII from ending up in a Slack message." (snippet only; a builder's framing, not a buyer's). — [Hacker News](https://news.ycombinator.com/item?id=46937696)
- Older HN thread: one commenter would "pay $500+ for a solution to my biggest bottleneck: aligning technical debt reduction with stakeholder urgency" (snippet only; thread predates 2026). — [Hacker News](https://news.ycombinator.com/item?id=44351749)
- Secondary summary of r/AI_Agents, r/Entrepreneur, r/SaaS (blog dated 2026-07-02, by a vendor selling to AI agencies; it links to Reddit search pages, not threads, and its quotes are paraphrases): "I can build anything and sell nothing"; "The money is real but it is boring"; "a mediocre agent with great distribution out-earns a brilliant agent nobody sees". It says realistic beginner income is one or two retainers at low four figures per month, that "$30k-month screenshots" are often course revenue, and that pitches like "we build custom AI agents" fail because buyers cannot picture the result. — [Ciela AI blog](https://ciela.ai/blogs/can-you-make-money-with-ai-agents-reddit)
- Creator side: a Product Hunt maker post argues creators' real problem is "what happens after the deal closes" (deliverables in notes, sponsorships in spreadsheets, missed invoices). Vendor framing, snippet only. — [Product Hunt](https://www.producthunt.com/p/undefined/creators-are-losing-money-on-brand-deals-and-don-t-realize-it)

### Inferences
- The clearest non-generic, merchant-voiced pains are narrow and operational: reproducing a specific cart/shipping-rate state, partial-refund math under discounts, and bulk catalog changes. None came with a price.
- The HN "one-person vendor" distrust is a direct constraint on the seller: critical-path, always-on agent products are a harder sell than one-off audits, reports, or deliverables the buyer owns outright.
- The Reddit-summary advice (sell one vertical outcome, show the result before the pitch) matches a proof-first outreach model, but it comes from a vendor blog whose examples (missed-call recovery for clinics/trades) are first-page ideas.

### Gaps
- No Reddit thread from r/SaaS, r/startups, r/AI_Agents, r/smallbusiness, r/NewTubers, r/ContentCreators, r/ecommerce or r/shopify was retrieved. Three searches aimed at them returned none. Reddit sentiment here is second-hand.
- No X posts were retrieved.
- No "I'd pay $X for an agent that..." quote from July-December 2026 was found anywhere.
- Creator pain around clipping/repurposing: no creator-voiced evidence found.

## Key Question 2: What AI-agent work is being posted on Upwork/Contra/LinkedIn and in YC's latest Requests for Startups?

### Takeaway
Upwork's fastest-growing AI demand in 2026 is video (AI UGC, AI video ads) and "AI integration", not bespoke agents, and a November 2026 OpenAI/Upwork study suggests AI work does not carry a real hourly premium. YC's Winter 2027 RFS has moved almost entirely to hardware, financing, government and owned models; none of its 11 requests is a solo-developer agent play.

### Cited Findings
- Upwork In-Demand Skills 2026 (published Feb 2026, based on 2025 hiring; snippet only): AI video generation and editing +329% YoY, AI integration +178%, AI data annotation +154%, e-commerce management +130%, AI chatbot development +71%; AI-named skills +109% vs +23% for the rest. — [Upwork research](https://upwork.com/research/in-demand-skills-2026); [Upwork press release](https://www.upwork.com/press/releases/upworks-in-demand-skills-2026-demand-for-top-ai-skills-more-than-doubles-as-ai-is-embedded-into-everyday-work)
- Upwork Monthly Hiring Insights, July 2026 (snippet only; page returned 403): "AI UGC" was the fastest-growing AI-related search YoY, followed by AI video creator, AI video generation and AI video ads; AI integration, full-stack AI developer and computer vision engineer also among fastest-growing searches. — [Upwork](https://www.upwork.com/research/upwork-monthly-hiring-insights-july-2026)
- OpenAI and Upwork study (2026-11-18, via TechRepublic, snippet only): AI-related freelance jobs advertise fixed-price budgets about 52% larger than comparable non-AI work, but the adjusted hourly difference is about 1.5%; the 52% "shouldn't be interpreted as a standard AI surcharge". This conflicts with an older Upwork claim of 40%+ higher hourly rates for AI work. — [TechRepublic](https://www.techrepublic.com/article/news-openai-upwork-ai-freelance-project-budgets/); older claim in [Upwork blog](https://www.upwork.com/blog/busting-ai-job-replacement-myths-on-upwork)
- Upwork says two of its top three AI search queries in a recent month were "AI agent" and "AI developer" (snippet only; month unclear). — [Upwork research](https://upwork.com/research/in-demand-skills-2026)
- Contra carries a listed service "Vibe Code Cleanup, Rescue & Maintenance" by an individual freelancer (listing seen in search results, not opened; price unknown). — [Contra](https://contra.com/s/B26rReYc-vibe-code-cleanup-rescue-and-maintenance)
- YC Requests for Startups, Winter 2027 (primary page). The 11 requests: Startups in a World of Abundant Space Access; The $15-an-Hour Expert; Robots Made in America; LLMs That Write Well; Plaid for Government Benefits; Wall Street for the Physical Buildout; Vertical Foundation Models; AI for City Hall; Data Center Supply Chain; AI for the Air-Gapped Economy; Own Your Intelligence. Quotes: "Today, nearly every company building with AI rents its intelligence."; "Anywhere a credential is the bottleneck, this model works."; "Start with permits, but also take on 311, public records, licensing, and inspections." — [Y Combinator RFS](https://www.ycombinator.com/rfs)
- Secondary coverage says the W27 list first appeared around 2026-10-27 and that seven of the 11 concern hardware, financing, government and work. — [Linas's Newsletter](https://linas.substack.com/p/yc-winter-2027-requests-for-startups); [Inc.](https://www.inc.com/ben-sherry/y-combinator-just-released-its-latest-startup-wishlist-heres-every-idea-it-has-for-founders/91297137)

### Inferences
- "Build me an AI agent" is a high-search but commoditised Upwork category; the hourly-rate data suggests no premium for it, which is bad news for a new seller with no reviews.
- The only W27 requests with any solo-dev angle are "The $15-an-Hour Expert" (AI that lets an uncredentialed worker do specialist tasks) and "Own Your Intelligence" (helping companies move off rented frontier models). Both are ideas to borrow framing from, not gigs.
- AI UGC/video is the fastest-growing paid category but is generation work, not agentic work, and is hard to do on free LLM tiers.

### Gaps
- No Upwork monthly report for August-November 2026 was found; no AI-agent-specific growth percentage or rate band for late 2026.
- No LinkedIn job posting data was collected.
- No Contra pricing data.

## Key Question 3: Which solo founders reported first revenue in 2026 with agentic services or micro-SaaS, what did they sell, at what price, and how did they get customers?

### Takeaway
The reachable examples are all self-reported and unverified, and the believable ones are small: a $230/month local SEO audit from 43 cold emails, ~$2K MRR from 68 customers, EUR 500 MRR in month one. The larger claims ($10k-20k MRR, $500k/month) are behind a paywall or openly doubted by readers.

### Cited Findings
All items in this section are Indie Hackers posts that returned HTTP 403; details are from search snippets only and are self-reported by the founders.
- A founder sent 43 cold emails over about three weeks, got 17 replies (mostly declines) and one paying client: a $230/month SEO audit for a local business. — [Indie Hackers](https://www.indiehackers.com/post/i-sent-43-cold-emails-with-my-own-tool-17-replied-1-paid-here-s-the-unofficial-launch-329774e623)
- A founder at "Day 35" with zero paying customers after personalised cold emails built from scans of each prospect's product; got one email reply, and reports the useful response came from a public teardown post rather than the inbox. — [Indie Hackers](https://www.indiehackers.com/post/day-35-of-trying-to-get-my-first-paying-customer-still-at-zero-here-is-what-the-data-is-actually-telling-me-db8cfeda1d)
- Lancer (Ivan Nedelkovski): an AI agent for Upwork lead generation; reported $10k MRR within about two months of launch and $20k later. Buyers appear to be agencies/freelancers bidding on Upwork. Acquisition method and price not visible (IH+ paywall). — [Indie Hackers](https://www.indiehackers.com/post/selling-his-agency-and-hitting-10k-mrr-within-60-days-of-launching-his-saas-sTo5m9qfhxXbruvhBIyH)
- Rapid Claw: about $2K MRR and 68 paying customers (about $29 per customer by division), letting small agency owners deploy agents for client email and scheduling "without touching a terminal". — [Indie Hackers](https://www.indiehackers.com/post/we-hit-2k-mrr-letting-people-deploy-ai-agents-without-touching-a-terminal-45cfa83e06)
- SEO Agento (Zain Shoaib): launched October 2025, built in three days, 2,600 signups and EUR 500 MRR in the first month; positioned as SEO for AI search. — [Indie Hackers](https://www.indiehackers.com/post/from-seo-to-ai-search-how-zain-shoaib-built-seo-agento-0f5d98406f)
- Polsia: founder claims nearly $500k/month under three months after launch as a "fully autonomous business"; a commenter called it "a high-level copywriting masterclass wrapped in a black-box product". Treat as unverified. — [Indie Hackers](https://www.indiehackers.com/post/growing-a-fully-autonomus-business-to-a-500k-mo-in-3-months-diZ8gkqMHm0CvEsc7Pfo)
- A DEV post reports a first payment of $49 on day 7 and $1,190 MRR by day 30, with the founder saying they underpriced. Product not identified in the snippet. — [DEV Community](https://dev.to/whoffagents/indie-hacker-revenue-models-one-time-vs-subscription-pricing-psychology-and-the-first-1k-mrr-3fp0)
- Another founder's first paid customer came from a Reddit community where they had been helping people for weeks before mentioning the tool (snippet only). — [Indie Hackers](https://www.indiehackers.com/post/i-built-my-ai-startup-now-comes-the-hard-part-finding-the-first-paying-customer-201dfb2374)

### Inferences
- Survivor bias is heavy: for each "first customer" post there are visible "Day 35, still zero" posts, and the zero-revenue founders mostly do not post at all.
- The two acquisition paths that recur are (a) public teardowns/audits posted where the buyer already is, and (b) weeks of helping in a niche community first. Cold email alone produced 1 paid from 43 in the best case seen and 0 in the other.
- The realistic first-revenue shape for the seller profile is a low-hundreds-of-dollars recurring audit or a sub-$50 self-serve tool, not a four-figure retainer.
- Lancer's result, if true, shows agencies and freelancers pay for lead-finding on marketplaces; it is also a product that sits in a platform's terms-of-service grey zone.

### Gaps
- No verified (Stripe-linked or third-party-confirmed) revenue figures were obtained.
- None of the examples is confirmed to be a solo founder based in India with zero network.
- Pricing and first-customer channel for Lancer and Polsia could not be read.

## Key Question 4: Which problems caused BY the AI wave create new demand?

### Takeaway
The best-evidenced AI-wave pains are (1) insecure and unfinished vibe-coded apps, with large public scans from 2026 and a clear price mismatch between agency rescues and founder budgets, and (2) volatile AI/token spend, with hard Ramp data. Model-deprecation breakage and eval gaps are real but evidenced mainly at enterprise scale, and the EU AI Act looks like a weaker small-business pain than the hype suggests.

### Cited Findings

Vibe-coded app security and rescue
- Researchers scanned 159,041 Lovable projects; of the Supabase-backed ones, 24,664 returned database records with no authentication. Disclosure reported alongside Handelsblatt on 2026-11-02 (snippet only). — [The Next Web](https://thenextweb.com/news/lovable-vibe-coding-security-crisis-exposed); [Cybernews](https://cybernews.com/security/lovable-ai-apps-expose-personal-information/)
- February 2026: a Lovable-hosted EdTech app exposed about 18K users through inverted auth logic; Lovable's position is that users are responsible for fixing flagged issues before publishing. — [The Register](https://www.theregister.com/2026/02/27/lovable_app_vulnerabilities)
- Individual audits (small samples, self-published): 62 Lovable apps, 63% with critical/high findings; 50 apps, 70% with RLS fully off (snippet only). — [DEV: audited 50 vibe-coded apps](https://dev.to/rishabh_kumar_6d865c83a4d/i-audited-50-vibe-coded-apps-heres-what-broke-1pb6); [DEV: Supabase RLS on 50 apps](https://dev.to/tgoldi/is-lovable-actually-secure-i-checked-the-supabase-rls-on-50-apps-38o2)
- Georgia Tech tracking cited by a vendor: 35 new CVEs attributed to AI-generated code in March 2026, up from six in January (snippet only, vendor blog). — [Empat](https://www.empat.tech/blog/vibecode-rescue)
- Many agencies now sell rescue: CodeClouds, Innowise, Monterail, Redwerk, Intellectsoft, Binary Studio, Cleveroad, Belitsoft (launched a rescue competency centre in November 2026). A vendor-written list puts hourly rates at $25-99 across ten US-facing firms. — [LITSLINK](https://litslink.com/blog/top-vibe-coding-cleanup-service-companies-in-the-us); [Monterail](https://www.monterail.com/blog/vibe-code-cleanup-services)
- Counter-view (DEV post, April 2026, opinion by a consultant selling an alternative): a proper rescue needs $10,000-15,000, while the typical non-technical founder's one-off budget is under $2,000, so the pool that can pay and will not simply regenerate the app is "vanishingly small". He recommends selling specs audits ($2,000-3,000), AI-coding governance setup ($3,000-5,000) and observability ($4,000-6,000) with roughly $1,500-3,000/month retainers to funded teams, and predicts AI tools will absorb rescue work within a year. All price points are his suggestions, not observed sales. — [DEV Community](https://dev.to/rentierdigital/vibe-code-rescue-is-the-next-goldrush-dont-mine-it-sell-picks-and-shovels-1kbn)

AI/token cost blowups
- Ramp (updated 2026-12-01): October 2025 to October 2026, token volume grew about 10.7x and token spend about 5x; month-over-month AI spend swung a median of 54%; 59% of businesses averaged swings of 40% or more; median business spent $16.22 per employee per month on AI, top 10% from $361; 83% of input tokens were cache-served; median business used 2 AI vendors (average 3.5). Named drivers: agentic multiplier, unapproved model-tier upgrades, multi-model sprawl, elastic billing, cache adoption gaps, billing opacity in agent workflows. One customer found $120,000 a year of AI spend not visible on any single provider dashboard. No breakdown by company size. — [Ramp](https://ramp.com/blog/what-drives-ai-token-cost-increases)
- Indie Hackers post: token prices fell 75-99% in the year while teams' monthly AI bills rose 2-3x (snippet only, 403). — [Indie Hackers](https://www.indiehackers.com/post/token-prices-are-at-an-all-time-low-our-ai-bill-doubled-heres-why-7aff3f8197)
- Gartner (March 2026, via Fast Company 2026-07-13, snippet only): agentic tasks use roughly 5-30x the tokens of a chatbot exchange. — [Fast Company](https://www.fastcompany.com/91571478/the-hidden-meter-running-on-your-ai)
- Mavvrik survey: one in four respondents delayed or cancelled an AI initiative over cost (snippet only; vendor survey). — [CIO](https://www.cio.com/article/4210684/your-ai-bill-just-came-due-nobody-warned-you-it-would-look-like-this.html)
- Reports that Uber exhausted its 2026 AI coding budget by April and Amazon spent $500M in a month are described as "reportedly" and are unverified. — [Reuters via The Star](https://www.thestar.com.my/tech/tech-news/2026/06/04/after-the-ai-binge-companies-balk-at-soaring-bills)

Agent failures and eval debt
- VentureBeat Pulse survey (June 2026, 157 organisations of 100+ employees): 49% said an agent or LLM feature that passed internal testing later caused a customer-visible problem; top complaint is that evals do not match real-world outcomes. — [VentureBeat](https://venturebeat.com/ai/the-agent-evaluation-gap-enterprise-ai-organizations-have-a-reality-alignment-problem-not-a-coverage-problem-and-most-are-shipping-to-production-anyway)
- LangChain "2027 State of Agent Engineering" (snippet only; page unreachable; survey said to run to 2026-12-07): 87% of teams run evals, up from 71%, mostly LLM-as-judge, but most lack confidence in catching production regressions. — [LangChain](https://langchain.com/state-of-agent-engineering)

Model deprecation and migration
- Practitioner estimate: a non-trivial single-integration migration takes two to four engineer-weeks excluding regression infrastructure; no public benchmark of full migration cost exists (snippet only, personal blog). — [tianpan.co](https://tianpan.co/blog/2026-04-13-the-model-deprecation-cliff)
- DEV post: OpenAI retired GPT-5.1 models on 2026-03-11 with automatic fallback routing to newer models (snippet only; not verified against OpenAI). — [DEV Community](https://dev.to/clawgenesis/gpt-51-was-retired-on-march-11-heres-what-broke-in-your-llm-app-1eep)
- A team pinned its model version and the provider deprecated it anyway (title-level evidence only). — [Towards Data Science](https://towardsdatascience.com/we-pinned-our-model-version-to-stay-safe-the-provider-deprecated-it-anyway/)

AI visibility ("GEO") for small businesses
- SOCi 2026 Local Visibility Index (350,000+ locations, vendor data, cited second-hand): ChatGPT recommends 1.2% of local business locations. — [Entrepreneur](https://www.entrepreneur.com/growing-a-business/is-your-small-business-invisible-to-chatgpt-and-google-ai/502677)
- Agencies cold-email owners with a fear pitch and sell monthly GEO retainers; critics call it a scam ("AI SEO Is a Scam: When the People Selling 'ChatGPT Rankings' Can't Even Rank Themselves") and argue organic AI visibility "can't be bought" (snippet only; opinion pieces, one by a competing vendor). — [BlitzMetrics](https://blitzmetrics.com/?p=105002); [groas](https://groas.com/post/your-brand-disappeared-from-chatgpt-don-t-buy-an-seo-rescue); [business.com](https://www.business.com/articles/should-you-hire-an-ai-seo-agency/)
- A DEV author says they audited 30 small businesses on AI visibility and lists common errors (title-level only). — [DEV Community](https://dev.to/jennamade/i-audited-30-small-businesses-on-their-ai-visibility-heres-what-most-are-getting-wrong-6k9)

EU AI Act
- Small-business exposure is mostly transparency: from 2026-08-02, businesses using AI chatbots or AI-generated content must label it (per a DEV explainer, not an official source). — [DEV Community](https://dev.to/devnova-tair/the-eu-ai-act-for-a-small-business-what-actually-applies-from-august-2026-and-what-is-just-panic-12a)
- The "AI Omnibus" entered into force around August 2026, moved high-risk obligations and extended SME flexibilities to small mid-caps (industry group source). — [ACT, 2026-08-06](https://actonline.org/2026/08/06/what-european-startups-and-smes-should-know-as-the-ai-omnibus-enters-into-force/)
- Cost figures: EUR 193k-330k to set up a quality-management system for a high-risk system, about EUR 71,400 a year to maintain; one expert estimates a five-person SaaS using third-party APIs has total exposure under EUR 50,000 (second-hand estimates). — [TechRound](https://techround.co.uk/artificial-intelligence/experts-comment-the-eu-ai-act-comes-into-force-this-august-will-it-help-or-hinder-european-startups/)

Creator sponsorship operations
- "87% of creators have been paid late, paid the wrong amount, or not paid at all" (attributed to a Business Insider survey via Digiday; original not checked). Also cited: 68% name payment delays as top frustration; 65% wait 30+ days; some agencies stretch to 90-120 days; 55% cite financial instability as main burnout source (Billion Dollar Boy, 1,000 UK/US creators, March 2026). The article is written by a vendor (TrySpansa) and states it was written by an AI. — [DEV Community / TrySpansa, 2026-04-18](https://dev.to/tryspansa/87-of-creators-get-paid-late-heres-what-actually-works-19pb)
- What creators and brands pay today, per the same vendor article: GRIN $399-699/month (brand side); partnrUP.ai free tier takes a 20% payout fee, $9/month Pro reduces it; TrySpansa takes up to 10% commission; YouTube Creator Partnerships is free with no payment protection. — [DEV Community / TrySpansa](https://dev.to/tryspansa/87-of-creators-get-paid-late-heres-what-actually-works-19pb)
- A creator-finance agency says creators on $3,000-10,000 deals routinely wait 60-90 days and attributes delay mostly to invoice errors (snippet only, vendor). — [Creators Agency](https://creatorsagency.co/blog/creator-invoice-template)

### Inferences
- Vibe-code security is the only AI-wave pain here where the damage is publicly measurable at scale, is dated to late 2026, and the platform explicitly pushes responsibility onto the founder.
- The rescue market has a hole: agencies price at $10k+ and founders have under $2k. A fixed-price, narrow, automated check-and-fix (for example auth and data-exposure only) fits that hole better than "full rescue". The same source warns that the hole may be small because founders can regenerate the app, and that tooling may absorb the work within a year.
- AI spend volatility is well evidenced but the data is about businesses with finance tooling, not five-person startups; whether tiny teams pay a third party for this is unproven.
- Evals and migration are a single underlying need (a regression set built from real inputs). Evidence of small teams paying outsiders for it was not found.
- EU AI Act compliance for small deployers looks like a labelling chore with shifting dates, which makes it a weak standalone service.
- Creator payment chasing is evidenced only by vendors; creators already balk at 10-20% platform fees, which suggests low willingness to pay for yet another tool.

### Gaps
- No evidence found on AI-slop detection demand, agent-security demand from small teams, or clipping/repurposing demand from creators.
- No data on how many vibe-coded app founders actually bought an audit or rescue, or at what price.
- LangChain survey figures by company size could not be read.
- EU AI Act dates after the Omnibus were not checked against official EU text.

## Key Question 5: For each pain, can a result be shown from PUBLIC information before a sale, and does it need sensitive data?

### Takeaway
Only three of the pains found can be demonstrated from public information alone: AI-visibility gaps, exposed vibe-coded apps (with a legal caution), and public storefront/catalog defects. The well-evidenced money pains (token spend, evals, migration, chargebacks, creator invoices) all need the buyer's private data, which a one-person unknown vendor will struggle to get.

### Cited Findings
- Buyers are wary of handing critical work to one-person vendors; one company demanded self-hosting and code escrow. — [Hacker News](https://news.ycombinator.com/item?id=46041165)
- Public teardowns produced better response than private cold email for at least one founder; cold email produced 1 paid from 43 for another (snippets only). — [Indie Hackers: Day 35](https://www.indiehackers.com/post/day-35-of-trying-to-get-my-first-paying-customer-still-at-zero-here-is-what-the-data-is-actually-telling-me-db8cfeda1d); [Indie Hackers: 43 cold emails](https://www.indiehackers.com/post/i-sent-43-cold-emails-with-my-own-tool-17-replied-1-paid-here-s-the-unofficial-launch-329774e623)
- Generic demos fail; buyers need to see their own case (vendor blog summarising Reddit). — [Ciela AI blog](https://ciela.ai/blogs/can-you-make-money-with-ai-agents-reddit)
- Exposed-app findings were produced by outside researchers scanning public projects at scale, showing such checks are technically possible from outside. — [The Next Web](https://thenextweb.com/news/lovable-vibe-coding-security-crisis-exposed)
- Ramp found AI spend that appeared on no single provider dashboard, which implies a cost audit needs billing and usage access. — [Ramp](https://ramp.com/blog/what-drives-ai-token-cost-increases)

### Inferences

Consolidated pain list (every row's evidence is cited in the sections above; the "agentic fix" and "public proof" columns are my inferences, not sourced claims):

| # | Pain | Who | Paying today | Why current options fail | Agentic fix | Public proof before sale? | Sensitive access? |
|---|---|---|---|---|---|---|---|
| 1 | Vibe-coded app leaks data (open Supabase tables, broken auth) | Non-technical founders on Lovable/Bolt-type builders | Rescue agencies at $25-99/hr; rescues quoted $10-15k | Founder budget under $2k; platform says security is the user's job | Agent that checks exposure, explains it in plain language, generates the policy fixes | Partly: passive checks of what the public app already serves. Reading other people's data without permission is a legal risk; stop at "table is readable", do not pull records | Fix stage needs project access |
| 2 | Prototype cannot go to production (no tests, specs, structure) | Same founders; small funded teams | Same agencies; suggested $2-6k audits and $1.5-3k/month retainers (unobserved) | Price mismatch; founders may just regenerate | Spec extraction and test generation agent | No | Yes, repository |
| 3 | Invisible in ChatGPT/AI recommendations | Local businesses, Shopify merchants | Monthly GEO retainers to agencies (amounts not found); merchants reportedly self-test 3-5 h/week (vendor estimate) | Agencies accused of fear-selling and vague promises; results slow to show | Agent that runs buyer-style prompts across assistants, records who is recommended, lists data gaps | Yes, fully public | No |
| 4 | AI bill swings 40%+ month to month | Startups shipping LLM features | The bill itself; spend-management tools | Alerts are not limits; spend spread across vendors | Agent that attributes spend to features, finds cache and model-tier waste | No | Yes, billing and logs |
| 5 | Features that passed tests still break for customers | Teams with agents in production | Eval/observability platforms | "Evals don't match real-world outcomes" | Agent that builds a regression set from real traces | No | Yes, production traces |
| 6 | Model retired, prompts and parsers break | Any team on hosted models | 2-4 engineer-weeks per integration (estimate) | Pinning does not prevent retirement | Migration agent that replays known-good cases on the new model | No | Yes, prompts and data |
| 7 | Brand-deal admin and late payment | Mid-size creators | 10-20% platform fees; managers | Tools are marketplaces or escrow, not the creator's own inbox workflow | Agent that tracks deliverables, drafts invoices, chases payment | No | Yes, inbox and contracts |
| 8 | Partial-refund math and shipping-rate disputes turning into chargebacks | Shopify merchants | Returns/shipping apps; support hours; $15-25 per chargeback | Apps "work one layer up" and miss edge cases | Agent that replays the order state and assembles dispute evidence | No | Yes, store admin |
| 9 | Bulk catalog changes become projects | Shopify merchants | Staff time, freelancers | Admin tooling is per-item | Agent that plans and applies bulk edits with preview | Partly: public storefront shows inconsistencies | Yes to apply changes |
| 10 | Finding and bidding on marketplace work | Agencies, freelancers | Lancer-type tools (reported $10-20k MRR, unverified) | Manual monitoring | Lead-qualifying and proposal-drafting agent | Yes (public job posts) | Platform terms-of-service risk |
| 11 | Agents with email/Slack access leaking content | Teams deploying internal agents | Unknown | Builder-stated, no buyer evidence | Policy layer between agent and tools | No | Yes |
| 12 | EU AI Act labelling duties | EU-facing small businesses using chatbots/AI content | Lawyers, checklists | Dates moved by the Omnibus; duties light | Site scan for unlabelled AI chat/content | Yes, public site | No |

The three with the strongest "already paying and still unhappy" signal:
1. Vibe-coded app security and rescue (rows 1-2). Paying: a visible agency market. Unhappy: prices are five times the typical founder budget, and November 2026 scans show tens of thousands of apps still exposed. Proof-first is possible with care. Weakness: buyers have little money and may regenerate rather than fix.
2. AI-recommendation visibility (row 3). Paying: retainers to GEO agencies. Unhappy: public accusations of scam selling and unclear results. Proof-first is easy and needs no access. Weakness: crowded with tools, outcomes are hard to guarantee, and a solo seller would be entering the same distrusted category.
3. AI spend volatility (row 4). Paying: the bills are real and measured (Ramp). Unhappy: 59% of businesses see 40%+ monthly swings. Weakness: no public proof is possible, it needs billing access, and none of the data is specific to small startups.

Fit against the seller's constraints:
- Rows 1, 3, 9, 10 and 12 allow a result to be produced from public information and sent with the first message. Rows 4-8 and 11 need trust first, which conflicts with zero network and the HN one-person-vendor distrust.
- Free LLM tiers are enough for audit-style, batch, low-volume work (rows 1, 3, 12); they are a poor fit for always-on agents (rows 7, 8, 11).
- One-off deliverables the buyer keeps (a report, a set of fixes) avoid the "what if you disappear" objection better than a hosted service.

### Gaps
- No evidence found of anyone converting public-proof outreach into sales at a known rate for any of these pains; the 1-in-43 cold email figure is a single anecdote for a different service.
- GEO retainer price levels were not found.
- Legal limits on probing third-party apps for exposure vary by country and were not researched.
- Whether the seller's target buyers (startups/small companies globally) include enough vibe-coded app founders with any budget is unknown.
