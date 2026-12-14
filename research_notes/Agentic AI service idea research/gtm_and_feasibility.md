# GTM and Practical Feasibility: Solo Developer in India, Zero Budget, Selling an Agentic-AI Productized Service to Startups (as of 14 Dec 2026)

> Reliability note for the report writer: almost every finding below comes from web-search result summaries, not from full-page reads. The two Indie Hackers case-study pages I tried to open returned HTTP 403, so those posts are cited by title/headline claim only. Most non-official sources are vendor blogs with a commercial interest (cold-email tools, Indian payment fintechs, AI-agency blogs). Where the search summary did not make clear which URL a figure came from, I mark it "(attribution uncertain)". Official/primary sources are marked "(primary)". Anything in "Inferences" or "Gaps" that is labelled "background knowledge" is NOT sourced from this research and must be verified.

## 1. Case studies of first B2B clients from zero network; proof-first vs generic outreach; cold email reply rates in 2026

### Takeaway
Generic cold email in 2026 averages roughly 3-4% replies on the tool vendors' own data (and well under 1% on the strictest datasets), while small, tightly targeted, specifically personalized batches are reported at roughly 6-18% replies in anecdotal founder posts. I found no verified 2026 case study that isolates the reply rate of a free-audit ("proof-first") offer; the evidence for it is advice plus small anecdotes.

### Cited Findings
- Instantly's 2026 benchmark: average cold email reply rate 3.43%; top quartile 5.5%; "elite" campaigns above 10%. — [Instantly benchmarks](https://instantly.ai/blog/cold-email-reply-rate-benchmarks/?lng=en)
- Smartlead ("State of Cold Email 2026", 850M+ emails): the median sender gets a 0.74% reply rate. — [Smartlead benchmarks](https://www.smartlead.ai/benchmarks)
- Belkins is reported as showing an average reply rate of 0.45% across 2025 campaigns under a strict net-new-contact methodology. This is far below Belkins' historically published figures, so treat as suspect until the page is read. — [Belkins 2026 study](https://belkins.io/blog/cold-email-response-rates?08608ed1_page=1)
- Apollo guidance: 3-5% is a realistic average, top performers 8-12%, under 3% signals a targeting or deliverability problem. — [Apollo](https://www.apollo.io/insights/what-is-a-good-benchmark-for-reply-rates-in-cold-outreach)
- SmartReach: about 3.4% average in 2026, down from about 5% in 2025 and 8.5% in 2019. — [SmartReach](https://smartreach.io/blog/cold-email-statistics/)
- Campaigns to fewer than 50 recipients average 5.8% replies vs 2.1% for large blasts; personalization and list quality are the biggest reply-rate factors (attribution uncertain, reported alongside Woodpecker's data). — [Woodpecker](https://woodpecker.co/blog/cold-email-statistics/%20)
- Generic AI-written emails often get under 1% replies; reply rates slid from about 8.5% (2019) to 3-5% entering 2026. — [DEV: The cold email reckoning](https://dev.to/jackbuilds/the-cold-email-reckoning-why-intent-based-outbound-is-the-only-b2b-lead-gen-that-works-for-solo-2eko)
- Indie Hackers anecdote (small A/B test): batch A 1.1% reply rate vs batch B 8.3%; the only difference was an opening line referencing something specific about the prospect. — [Indie Hackers](https://www.indiehackers.com/post/the-one-line-a-b-test-that-7xd-my-cold-outreach-reply-rate-no-fancy-tools-needed-a199610893)
- Indie Hackers post headline: "I sent 43 cold emails with my own tool, 17 replied, 1 paid" (about 40% reply, about 2.3% paid conversion on sends). Page not readable (403); details such as price and time-to-payment unverified. — [Indie Hackers](https://www.indiehackers.com/post/i-sent-43-cold-emails-with-my-own-tool-17-replied-1-paid-here-s-the-unofficial-launch-329774e623)
- Indie Hackers post headline: "My cold outreach went from 2% to 18% reply rate" (framework unverified, 403). — [Indie Hackers](https://www.indiehackers.com/post/my-cold-outreach-went-from-2-to-18-reply-rate-heres-the-exact-framework-i-m-using-now-a53ecc486b)
- Indie Hackers post headline: "I doubled my outreach volume for 30 days and revenue didn't move; 214 replies later I found the real bottleneck"; the search summary says the bottleneck was lead selection, not volume. — [Indie Hackers](https://www.indiehackers.com/post/i-doubled-my-outreach-volume-for-30-days-and-revenue-didnt-move-214-replies-later-i-found-the-real-bottleneck-47218173b0)
- Advice for cold messages: lead with a low-risk free micro-deliverable (1-page audit, mockup, checklist, small snippet); "stop pitching; lead with the audit" (attribution uncertain between these two results). — [Open Forem](https://open.forem.com/leo_popov0123/how-to-get-replies-to-cold-messages-18db); [GrowthMentor](https://www.growthmentor.com/blog/why-cold-outreach-gets-no-replies)
- One guide sets a target of 8-15% positive or neutral replies and says anything above 5% means messaging has traction (more optimistic than the tool benchmarks; attribution uncertain). — [cut-the-saas](https://cut-the-saas.com/guides/sales-outreach)

### Inferences
- A working planning range: generic 1-4% replies; specific personalized small batches 6-18% replies; paid conversion on sends in the low single digits at best (one anecdote: 1 of 43). So 100-300 well-targeted, individually researched messages is a realistic order of magnitude to land 1 paying customer, with wide variance.
- Proof-first (send the audit result itself) is the logical extreme of "specific opening line" personalization, which is the one lever with any (anecdotal) measured lift here (1.1% to 8.3%). The lift for an actual audit is unmeasured in what I found.
- An agentic-AI service is well placed to produce the per-prospect audit cheaply, which is the only way a solo seller can afford proof-first at 5-15 prospects per day.

### Gaps
- No verified 2026 case study with reply and conversion rates specifically for free-audit / proof-first outreach.
- No readable full case study with time to first payment (Indie Hackers blocked fetches).
- Vendor benchmarks conflict by an order of magnitude (0.45%-0.74% vs 3.4%) because of methodology (replies per email sent vs per prospect, positive vs all replies); not resolved.

## 2. Cold email on zero budget: sender rules, domain, authentication, warmup, volumes, legal

### Takeaway
Google's hard requirements bite at bulk scale (about 5,000/day to Gmail), far above a solo seller's volume, but every sender needs SPF or DKIM and low complaint rates. Deliverability guides uniformly assume a custom (ideally separate) domain with SPF, DKIM and DMARC and a 2-4 week warmup to about 25-50 emails/day per mailbox; cold B2B email is lawful in the US and (with documented legitimate interest) in most of the EU.

### Cited Findings
- Google defines a bulk sender as one sending close to 5,000 messages within 24 hours to personal Gmail accounts; all mail from the same primary domain counts together (primary). — [Google sender guidelines FAQ](https://support.google.com/mail/answer/14229414?rd=1)
- Gmail requires a DMARC record from every bulk sender (primary). — [Google Workspace admin help](https://support.google.com/a/answer/14229414)
- Bulk senders need SPF and DKIM both passing plus DMARC at least p=none with From-domain alignment; non-bulk senders need at least one of SPF or DKIM. — [MailReach](https://www.mailreach.co/blog/gmail-sender-guidelines)
- Bulk senders also need one-click unsubscribe (RFC 8058) on promotional mail and a spam rate under 0.3% in Postmaster Tools. — [Tomba](https://tomba.io/blog/gmail-sender-guidelines); one source gives a 0.10% complaint threshold instead — [DEV](https://dev.to/bounceproof_05/gmail-deliverability-guide-2025-2026-what-has-changed-and-what-you-must-fix-now-1pb6)
- Suggested warmup caps on a new domain: 5/day in week 1, 10-20/day in weeks 2-3, 25-30/day from week 4. — [LeadHaste](https://leadhaste.com/blog/gmail-email-deliverability-guide)
- Alternative guidance: publish SPF/DKIM/DMARC before any sends, warm for 2-4 weeks, start at 5-10 per mailbox per day, DIY ceiling 30-50/day; use a separate domain or subdomain for cold outreach to protect the main domain. — [Unify](https://unifygtm.com/explore/cold-email-domain-infrastructure-2026)
- US CAN-SPAM: cold B2B email needs no prior consent; obligations are accurate sender identification and a working opt-out; penalties cited as up to $51,744 per email (another source: $50,120). — [Instantly compliance guide](https://instantly.ai/blog/b2b-email-list-compliance-gdpr-canspam); [Rework](https://resources.rework.com/libraries/outbound-prospecting/cold-outreach-laws-explained)
- EU/UK GDPR: B2B cold email generally relies on legitimate interest (Recital 47); do a written Legitimate Interest Assessment and target role-relevant recipients; Germany (UWG section 7) is stricter than baseline GDPR for B2B email. — [Rework](https://resources.rework.com/libraries/outbound-prospecting/cold-outreach-laws-explained); [Instantly](https://instantly.ai/blog/b2b-email-list-privacy-consent-legitimate-interest/)
- India: no single clearly defined law directly regulating B2B cold email; it intersects with the DPDP Act 2023, which requires data fiduciaries to obtain consent and give notice for processing personal data. Sources conflict on how this applies to cold outreach. — [echai.ventures](https://echai.ventures/startingup/cold-outreach/is-it-legal-to-cold-email-people-in-india-and-do-i-need-their-consent-first)

### Inferences
- At the volumes that proof-first outreach implies (5-30 hand-researched emails/day) the seller is nowhere near the bulk-sender threshold, so the binding constraint is reputation and complaints, not the 5,000/day rule.
- Strictly $0 is possible only by sending from a free mailbox (for example a personal gmail.com address), which the provider authenticates; no guide I found recommends this, and a free-mail address pitching a B2B service to funded startups costs credibility. A domain (roughly $10-15/year, background knowledge, not sourced here) is the one expense that is hard to avoid if cold email is a primary channel. Without it, LinkedIn/Reddit/X DMs become the primary channels and email a secondary one.
- Since the target customers are worldwide startups, the US (CAN-SPAM, opt-out based) is the legally easiest market; Germany should be deprioritised for cold email.

### Gaps
- I found no source for free Gmail's daily send cap or for how free personal Gmail accounts fare for cold outreach in 2026 (background knowledge: about 500 recipients/day cap for free Gmail; unverified).
- No sourced list of genuinely free warmup or sending tools; no sourced domain price.
- India DPDP applicability to emailing foreign business contacts is unresolved; needs the Act/Rules text or a lawyer.
- Outlook/Microsoft sender rules were not covered by the results.

## 3. LinkedIn, X and Reddit in 2026

### Takeaway
LinkedIn free accounts allow roughly 100 connection requests per rolling week with very few personalized notes, so volume is capped at about 15/day; X build-in-public mostly reaches other founders and is slow for small accounts; founder subreddits restrict promotion to designated threads and are full of builders rather than buyers, with r/SideProject the most permissive.

### Cited Findings
- LinkedIn publishes no official number; the commonly cited baseline is about 100 connection requests per rolling 7-day window (estimates range about 80-200 depending on account trust/history). — [PhantomBuster](https://phantombuster.com/blog/social-selling/linkedin-connection-request-limit/); [Salesforge](https://www.salesforge.ai/blog/linkedin-connection-request-limit)
- Free/Basic members are reported to be limited to 5 personalized connection notes per month (another source says about 5 per week; unsettled). — [Taplio](https://taplio.com/blog/linkedin-connection-request-limit)
- Limits vary by the account's "trust score". — [La Growth Machine](https://lagrowthmachine.com/linkedin-limits/?from=footer)
- LinkedIn's professional user base with company-anchored profiles is argued to give higher-intent B2B leads than X; X skews to founders/indie hackers, LinkedIn to operators and potential B2B customers (opinion pieces; attribution uncertain). — [Everything PR](https://everything-pr.com/x-twitter-b2b-smb-lead-generation-2026); [echai.ventures](https://echai.ventures/how-founders-use-ai/social-community/does-building-in-public-still-work-in-the-ai-era-and-how-do-founders-do-it-well)
- X: a founder reports 47 followers after 3 months of building in public. — [DEV](https://dev.to/jackbuilds/i-built-in-public-for-3-months-and-got-47-followers-heres-what-actually-works-for-solo-4n07)
- X: an Indie Hackers analysis headline claims that across 4,965 startups with verified revenue, a small X following was not better than none (page not read). — [Indie Hackers](https://www.indiehackers.com/post/i-assumed-a-small-x-following-was-better-than-none-in-4-965-startups-with-verified-revenue-it-wasnt-FkLboWNuDwAxrubLVU0r)
- X: MRR-screenshot posting is described as stale in 2026; replies and DMs are the real sales channel while posts build trust (attribution uncertain). — [Foundra](https://www.foundra.ai/key-reads/build-in-public-x-2026-after-algorithm-shift); [Typpout](https://typpout-landing.pages.dev/blog/x-twitter-b2b-lead-generation)
- Reddit: r/SideProject is the most welcoming to self-promotion provided you respond to feedback; r/startups allows self-promotion only in designated weekly threads; r/SaaS is listed as no self-promotion or only in a feedback thread (sources differ); r/AI_Agents is listed as limited self-promotion with links in comments. — [Dupple](https://dupple.com/learn/best-subreddits-to-promote-saas); [Redship](https://redship.io/best-subreddits/saas); [SaaSCity](https://saascity.io/best-subreddits-for-indie-hackers)
- Reddit: r/SaaS and r/startups are described as echo chambers of builders talking to builders; real buyers are in niche communities; participate for weeks before any promotion; direct "check out my SaaS" posts get removed and can get the account banned. — [DEV Reddit guide](https://dev.to/jackbuilds/the-complete-guide-to-reddit-marketing-for-saas-in-2026-19c4)
- Reddit: an Indie Hackers founder reports 47 B2B customers from Reddit without ads; "Reddit doesn't hate self-promotion, it hates useless self-promotion" (page not read; time frame unknown). — [Indie Hackers](https://www.indiehackers.com/post/how-i-found-47-b2b-customers-on-reddit-without-ads-or-spam-987fe0d39f)

### Inferences
- For this seller the buyers ARE startup founders, so the "founder subs are only builders" objection is weaker than for typical SaaS; founder subreddits are a legitimate audience, but only through value posts (teardowns, benchmarks, free audits offered in comments or designated threads).
- With about 100 LinkedIn invites/week and almost no notes, the practical play is a note-less connect followed by a message after acceptance carrying the proof artifact; expect a few dozen new founder conversations a month at most.
- X is a long-horizon trust asset, not a 60-90 day lead source for a zero-follower account.

### Gaps
- No primary subreddit rules pages were read (Reddit is hard to fetch); the rules above are third-party summaries and change often. Check each sidebar before posting. r/indiehackers rules not found.
- No data on LinkedIn automation ban rates in 2026 or on LinkedIn message/InMail limits for free accounts.
- No measured data on which Reddit post formats (teardown, benchmark, free audit) generate leads.

## 4. Free lists of recently funded/launched startups and free founder-email finding

### Takeaway
I found sourced data only for the email-finder free tiers: Hunter gives 50 free credits/month and Apollo about 75; lead-list sources were not covered by the search results.

### Cited Findings
- Hunter's free plan: 50 credits/month, usable across all tools, no time limit (primary). — [Hunter help center](https://help.hunter.io/en/articles/11060999-hunter-s-free-plan)
- Apollo's free plan: about 75 credits/month (900/year), no time limit (third-party pricing review; verify on the official page). — [Enrich Labs](https://www.enrichlabs.ai/blog/apollo-pricing); official page: [Apollo pricing](https://www.apollo.io/pricing?product=sales)

### Inferences
- Roughly 125 verified emails/month from the two free plans combined is enough for a proof-first cadence of about 5 new prospects per working day, which matches the volume a solo seller can personalize anyway.

### Gaps
- No sourced findings on the YC company directory, Product Hunt, Show HN/Launch HN, Crunchbase free, Wellfound, BetaList or TrustMRR as free list sources. Background knowledge (unverified here): the YC directory, Product Hunt launches and HN Show/Launch posts are publicly browsable for free, and founders of very early startups often list contact details on their site, GitHub or X profile.
- No sourced findings on free email-pattern guessing/verification tools.

## 5. Receiving international payments from India as an individual

### Takeaway
Stripe remains invite-only in India and is not a realistic option for an individual; the workable routes are PayPal (available but expensive, about 4.4% plus FX markup), bank-transfer collectors such as Wise/Payoneer/Skydo, or a merchant of record such as Dodo Payments (4% + $0.40). Export services are zero-rated and GST registration is generally not required under Rs 20 lakh turnover, so starting without a company is feasible in principle.

### Cited Findings
- Stripe is offering its services by invite only in India; new businesses must request an invite (primary). — [Stripe support](https://support.stripe.com/questions/moving-to-invite-only-in-india); [Stripe India exports docs](https://docs.stripe.com/india-exports)
- Stripe international payments in India are open only to registered businesses (company, LLP, sole proprietorship); an individual can only receive domestic transactions (competitor source). — [Wise India blog](https://wise.com/in/blog/stripe-payment-gateway-india)
- Alternatives most often named for Indian exporters: Skydo, Wise Business, Payoneer, PayPal, Dodo Payments, or direct SWIFT wire via an AD bank; Skydo and similar are described as open to any Indian business with PAN/Aadhaar/GST. — [Skydo](https://www.skydo.com/compare/stripe-alternatives); [Winvesta](https://www.winvesta.in/blog/businesses/stripe-alternatives-for-india-best-payment-platforms-for-freelancers-and-businesses)
- PayPal India official fee for receiving international commercial transactions: 4.40% + a fixed fee based on currency (primary). — [PayPal India merchant fees](https://PayPal.com/in/webapps/mpp/merchant-fees)
- PayPal all-in cost claimed at about 7-8% once a 3-4% FX markup and 18% GST on the fee are included (competitor marketing blog). — [Winvesta](https://www.winvesta.in/blog/businesses/the-real-cost-of-paypal-for-indian-freelancers-in-2026)
- PayPal ended domestic INR payments in April 2021; FIRA copies are kept in the account for 12 months (attribution uncertain). — [Wise India blog](https://wise.com/in/blog/how-to-use-paypal-india)
- Dodo Payments (merchant of record) headline fee: 4% + $0.40 per transaction; positions itself for micro-SaaS, indie hackers and solopreneurs in India and worldwide. — [Fungies review of Dodo](https://fungies.io/dodo-payments-review-2026); [Dodo Payments blog](https://dodopayments.com/blogs/top-merchant-of-record-for-saas-india)
- Lemon Squeezy and Paddle: 5% + $0.50 per transaction; Lemon Squeezy (acquired by Stripe) is said to work mainly with private limited companies and Indian merchants report onboarding delays/rejections; Paddle is described as built for corporations rather than individual sellers (sources are a competitor, Dodo, and Payhip). — [Dodo Payments blog](https://dodopayments.com/blogs/top-5-alternatives-to-lemon-squeezy); [Payhip](https://payhip.com/blog/?p=6261)
- Winvesta's 2026 comparison: Wise Business about 1.6-1.8% conversion cost; Payoneer 2-3% markup, about 4% all-in (vendor table, internally inconsistent). — [Winvesta 2026 guide](https://www.winvesta.in/blog/freelancers/how-to-receive-international-payments-as-a-freelancer-in-india-2026-guide)
- GST: registration threshold for services is Rs 20 lakh (Rs 10 lakh in special category states); export of services is zero-rated, so a freelancer serving only foreign clients can stay unregistered until the threshold; many register voluntarily to file an LUT. — [Xflow](https://www.xflowpay.com/blog/gst-for-freelancers); [IncorpX](https://www.incorpx.io/blog/gst-export-of-services-freelancers-india)
- With GST registration, either file an LUT and export without paying IGST, or pay 18% IGST and claim a refund; LUT filing is quick and valid for the financial year. — [Karbon](https://www.karboncard.com/blog/lut-gst-exports-guide); [Skydo](https://www.skydo.com/receive-international-payments-in-india/freelancer)
- Banks charge about Rs 500-2,000 per FIRC; Skydo says it provides FIRA free. Skydo also claims an October 2026 Export Declaration Form (EDF) requirement involving monthly filing by freelancers; single-source, uncorroborated. — [Skydo](https://www.skydo.com/receive-international-payments-in-india/freelancer)

### Inferences
- Lowest-friction day-one setup for an individual with no company and no GST: PayPal invoice (works with most startup buyers, costly) plus a bank-transfer option (Wise/Payoneer/Skydo-type virtual account) for larger invoices. On a $500 audit PayPal costs roughly $22 at the headline rate and perhaps $35-40 all-in; tolerable for the first few sales.
- A merchant of record (Dodo) matters only once selling a self-serve subscription with card checkout and global sales-tax exposure; for invoiced services to a handful of clients it is optional.
- Payment setup is not a blocker to starting, but KYC onboarding can take days, so it should be done before outreach begins.

### Gaps
- Not verified from primary sources: whether Dodo Payments, Wise, Payoneer, Skydo or Infinity onboard an Indian individual with only PAN/Aadhaar and no GST or business registration in late 2026. Razorpay international and Infinity specifics were not found.
- Whether Wise still offers receiving accounts to Indian residents in 2026 was not confirmed.
- Income-tax treatment (for example presumptive taxation) and the EDF claim need a CA or primary source.

## 6. Pricing benchmarks and free-pilot-to-paid tactics

### Takeaway
Productized AI audits by solo operators cluster at about $250-1,000 for small businesses and $1,500-5,000 for mid-market, with the paid audit used as the entry point to a fixed-scope build or a retainer; small-business retainers are quoted at $300-1,500/month. All figures are from agency/consultant marketing blogs.

### Cited Findings
- Solo-operator AI automation audits: roughly $1,500-5,000 for a one-time 5-10 day engagement; the audit is described as one of three productized one-off services that became reliable entry points in the 2026 AI services market. — [BetOnAI](https://betonai.net/ai-automation-audit-paid-service-2026-solo-operators-1500-5000-engagement-implementation-retainers/)
- Productized audit pricing of $250-1,000 for small-business engagements and $1,500-5,000 for mid-market (attribution uncertain). — [SignalArc](https://signalarc-io.pages.dev/blog/how-much-does-an-ai-audit-cost.html)
- Examples of flat-fee positioning: a $997 flat audit; a $2,500 audit with a "no fit, no fee" guarantee (attribution of the $997 example uncertain). — [Negodiuk AI](https://negodiuk-ai.pages.dev/blog/what-2500-ai-audit-buys); [Andrew Zoll](https://andrewzoll-com.pages.dev/blog/ai-consultant-pricing-small-business/)
- Small-business monthly retainers $300-1,500 (attribution uncertain); a $10,000/month retainer cited as a benchmark against a full-time AI hire for larger clients. — [Lilach Bullock](https://www.lilachbullock.com/how-to-price-ai-services-small-business-clients/); [Vantaige rate card](https://vantaige.io/blog/2026-ai-automation-rate-card-operators-charge)
- Sequencing advice: sell a fixed-fee paid audit that leads into a fixed-scope build or retainer; offer the small flat-fee audit when prospects hesitate on a retainer. — [The Solo Creators](https://thesolocreators.com/prompts/fixed-fee-audit-that-leads-into-your-retainer/); [MindStudio](https://mindstudio.ai/blog/how-to-sell-ai-consulting-hours-ladder-framework)

### Inferences
- A first-time seller with no track record, selling cross-border from India, should expect to land at the bottom of these bands: a free mini-audit as the outreach hook, then a paid full deliverable around $200-1,000, then a $300-1,500/month recurring run. This is my inference, not a sourced benchmark.
- The "no fit, no fee" guarantee is a zero-cost trust substitute for a seller without references.

### Gaps
- No data on free-pilot-to-paid conversion rates, and no pricing data specific to first-time or India-based sellers.
- No independent (non-vendor) pricing survey found.

## 7. Free infrastructure and free LLM API capacity

### Takeaway
A $0 stack is feasible for a handful of clients but with two real catches: Vercel's Hobby plan forbids commercial use, and free LLM tiers are small, volatile and often train on your data (Gemini's unpaid tier explicitly does outside the EEA/UK/Switzerland), which is a problem when processing client data.

### Cited Findings
- Vercel Hobby plan is restricted to non-commercial, personal use only (primary). — [Vercel docs](https://vercel.com/docs/plans/hobby)
- Render: 750 free instance hours/month for web services; free services spin down after about 15 minutes of inactivity; described as allowing commercial use. — [Render](https://render.com/articles/platforms-with-a-real-free-tier-for-developers-in-2026); [Flavio Copes, checked Sept 2026](https://flaviocopes.com/hosting-free-tiers/)
- Cloudflare Workers free: about 100,000 requests/day shared with Pages Functions, 10 ms CPU per request; Error 1027 past the limit until midnight UTC; Cloudflare Pages described as commercial-friendly. — [Flavio Copes](https://flaviocopes.com/hosting-free-tiers/)
- Supabase free: 500 MB database, 50K users; project pauses after 1 week idle. Neon free: 0.5 GB storage, 100 compute hours/month, scale-to-zero with cold starts (attribution uncertain across comparison posts). — [Flavio Copes](https://flaviocopes.com/hosting-free-tiers/); [DEV free tiers](https://dev.to/pickuma/best-free-tiers-for-developers-in-2026-saas-paas-iaas-tools-54og)
- Gemini free tier (third-party, conflicting): now Flash-family only after 2.0 Flash/Flash-Lite shut down 2026-06-01 and 2.5 Pro left the free tier in April 2026; one June 2026 guide lists a Flash model at 1,500 requests/day; limits described as the vaguest published. — [OpenRouter comparison](https://openrouter.ai/blog/tutorials/free-llm-apis-compared/); [DEV](https://dev.to/hirak8/best-free-ai-apis-for-developers-2026-with-real-rate-limits-1k5l)
- Groq free tier (third-party, conflicting): llama-3.1-8b-instant at 30 RPM, 14,400 requests/day, 500,000 tokens/day; Llama 3.3 70B about 30 RPM and about 1,000 requests/day; a September 2026 post says Groq dropped Llama chat models from its free plan. — [OpenRouter comparison](https://openrouter.ai/blog/tutorials/free-llm-apis-compared/); [We The Flywheel](https://wetheflywheel.com/en/ai-model-access/free-llm-api-tiers/)
- Cerebras (conflicting): about 1M tokens/month free vs a $5 30-day trial with "no permanently free tier"; one report says a card is now required. — [Novita](https://blogs.novita.ai/free-llm-api-comparison-2026/); [KDnuggets](https://kdnuggets.com/5-free-llm-api-providers-you-can-use-in-2026)
- OpenRouter free models: 20 RPM and 50 requests/day; OpenRouter itself warns free-tier limits change frequently. — [OpenRouter comparison](https://openrouter.ai/blog/tutorials/free-llm-apis-compared/)
- Gemini API terms: for unpaid services Google uses submitted content and responses to provide, improve and develop its products, and human reviewers may read them; for paid services it does not; enabling Cloud Billing makes usage "paid" for data-use purposes; in the EEA, Switzerland and UK the paid data terms apply to all services (archived 2025 terms versions, primary; check current). — [Gemini API terms archive](https://ai.google.dev/gemini-api/terms-archive/terms_10_07_25); [Gemini data logging policy](https://ai.google.dev/gemini-api/docs/logs-policy)
- Groq: all customers can enable Zero Data Retention in Data Controls (primary); its Services Agreement is reported to bar training on inputs/outputs without customer permission (third-party). — [Groq "Your data"](https://console.groq.com/docs/your-data); [Developers Digest](https://www.developersdigest.tech/blog/which-ai-apis-train-on-your-data)
- OpenRouter does not train on inputs/outputs itself but underlying providers may; account privacy settings can block routing to training providers, with separate switches for free endpoints (primary). A 2026 review found nine of nineteen free models ran on providers that may train on prompts. — [OpenRouter privacy docs](https://openrouter.ai/docs/guides/features/privacy-and-logging); [Digital Applied census](https://www.digitalapplied.com/blog/free-and-promo-tier-data-terms-census)

### Inferences
- Capacity: an agent run of 20-50 LLM calls means a 1,000-1,500 requests/day free quota supports roughly 20-70 runs/day, enough for prospect audits plus 3-5 clients on daily or weekly batch jobs, but not for interactive or high-frequency agents. OpenRouter free (50 requests/day) is only a fallback.
- Design for provider churn: free quotas and model line-ups changed several times in 2026, so the agent should route across providers and degrade gracefully.
- Free-tier use is fine for analysing a prospect's PUBLIC data (website, repo, docs) in outreach audits. Once a paying client's private data is involved, the Gemini unpaid tier is inappropriate; the first client revenue should fund a paid key or a no-training provider setting.
- Host on Cloudflare (Workers/Pages) or Render rather than Vercel Hobby to stay within terms.

### Gaps
- Official current rate-limit tables were not read for any provider; all numbers are third-party and mutually inconsistent.
- No explicit statement found on whether Groq, OpenRouter or Gemini free tiers permit commercial use.
- No sourced findings on Fly.io, Hugging Face Spaces, Streamlit Community Cloud or GitHub Actions scheduler limits (background knowledge: GitHub Actions cron is free for public repositories and has a monthly minute allowance for private ones; unverified here).

## 8. Failure modes, timelines and base rates

### Takeaway
There is no reliable base rate for solo founders landing a paying B2B customer in 60-90 days; anecdotes range from 45-61 days to 10 months to 826 days, and community sentiment is that most never get there. The recurring documented failure modes are bad lead selection, generic messaging and adding volume instead of fixing targeting.

### Cited Findings
- One founder: first SaaS took 826 days to a paying customer, the second took 61 days; "the difference wasn't the product". — [Indie Hackers](https://www.indiehackers.com/post/my-first-saas-took-826-days-to-get-a-paying-customer-my-second-took-61-the-difference-wasnt-the-product-d96f411c7c)
- One B2B SaaS founder: about 100 registrations, about 10 active users and 1 paying customer 45 days after starting. — [Indie Hackers](https://www.indiehackers.com/post/45-days-from-idea-to-first-paying-customer-b2b-saas-d9bbb2aac8)
- One solo founder: 150 cold calls, 0 customers, then a $15 Facebook ad produced the first paying user, over 3 months. — [Indie Hackers](https://www.indiehackers.com/post/150-cold-calls-0-customers-then-a-15-facebook-ad-got-me-my-first-paying-user-sharing-everything-ive-learned-in-3-months-building-a-saas-TLjPVmhvvUZFfq7KBhw3)
- Headline: "0 to 1 took 10 months; 1 to 30k took 12 months". — [Indie Hackers](https://www.indiehackers.com/post/0-1-took-10-months-1-30k-took-12-months-38de25db47)
- A forum comment in a thread on time to first 10 paying customers says the majority don't get to that point (opinion, not a measured rate). — [Indie Hackers](https://www.indiehackers.com/post/how-long-did-it-take-you-to-get-your-first-10-paying-customers-7cff5f8701)
- Doubling outreach volume for 30 days did not move revenue; the bottleneck was lead selection. — [Indie Hackers](https://www.indiehackers.com/post/i-doubled-my-outreach-volume-for-30-days-and-revenue-didnt-move-214-replies-later-i-found-the-real-bottleneck-47218173b0)
- Tight targeting matters more than volume for a solo founder (attribution uncertain). — [cut-the-saas](https://cut-the-saas.com/guides/sales-outreach)

### Inferences
- These anecdotes are survivorship-biased (people who eventually got a customer post about it), so the true 60-90 day success rate is lower than they suggest; "possible but a minority outcome" is the honest framing.
- A service sold with a delivered proof artifact should convert faster than SaaS because there is no adoption curve, but nothing found here quantifies that.
- A realistic plan: weeks 1-2 setup (payment KYC, domain/warmup if used, profile, 2-3 public sample audits); weeks 3-10 about 5-10 proof-first touches per working day (roughly 200-400 total) across email and LinkedIn plus weekly Reddit value posts; a first paid deal within 60-90 days is plausible on the reply/conversion ranges in section 1 but far from assured. Pre-commit to a kill/pivot criterion (for example under 3% replies after 150 targeted sends means the offer or the segment is wrong).
- India-specific friction to budget for: time-zone gap for calls, payment-method trust, and the absence of references; these push toward async, artifact-led selling and low entry pricing.

### Gaps
- No survey or dataset with time-to-first-revenue distributions for solo founders or freelancers was found.
- No 2026 case study specific to an India-based solo seller of AI services to foreign startups.
