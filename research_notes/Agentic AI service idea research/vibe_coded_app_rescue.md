# Vibe-Coded App Rescue / Production-Readiness / Security Review Service (solo seller, India, zero budget) — fact file as of 14 Dec 2026

Reading notes for the report writer:
- Research was done through web search and page fetches on 14 Dec 2026. Reddit, X and Discord threads could not be retrieved directly (search returned no Reddit threads even with site filters), so first-person founder posts are NOT quoted here. Demand evidence is from researcher write-ups, news coverage, vendor pages and marketplace snapshots.
- Many sources are vendor blogs with a stake in the numbers. These are marked "vendor" or "self-reported".
- Items marked UNVERIFIED were seen only in a search summary or a secondary source and were not checked against the primary source.
- Nothing here is legal advice.

## 1. Demand evidence (2025-2026 incidents, the Nov 2026 scan of 159,041 Lovable projects, founder pain)

### Takeaway
The security problem is real, large and repeatedly documented by independent researchers through 2026, with the November 2026 Crissy Field / Handelsblatt study as the freshest trigger. What is weak is evidence that owners act on it: in the one study that measured it, only about 2.3% of notified owners fixed the hole a month later.

### Cited Findings
**The Nov 2026 study (159,041 projects)**
- The study was run by Crissy Field, a Hamburg security firm, with the German newspaper Handelsblatt (journalist Lina Knees); first reported 2 Nov 2026. — [The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/), [Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study)
- Numbers: 159,041 Lovable projects published Dec 2025 to Sep 2026; 34,545 used Supabase; in 24,664 the database returned records without a login; in 7,403 (about 30% of 24,664) exposed tables held email addresses, across 10,560 tables. — [Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study), [The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/)
- Method, phase 1 (passive): Common Crawl archives searched with tools such as DuckDB using HTML metadata, JS bundle patterns and platform fingerprints; no port scanning or subdomain brute-forcing; static analysis of client assets to detect Supabase; apps loaded in a browser without logging in, and 24,664 fetched database records on page load. — [The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/)
- Method, phase 2 (active): using the publishable key each site already sent to browsers, the team made read-only requests, including a GET to the PostgREST root (`/rest/v1/`) that returns the schema, and scanned returned payloads for email addresses. They retrieved partial slices, not full dumps, and withheld victim URLs and scripts "for ethical reasons". — [The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/)
- Worst cases reported: more than 1,000 records with passport numbers from one provider; more than 80,000 user profiles and more than 200,000 private chat messages from a German forum; 280,000 customer emails in one CRM. — [The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/)
- Caveats: the sample is from Common Crawl and is "not representative of all Lovable apps"; the numbers "are not a confirmed leak rate"; some exposed tables may be public on purpose (blog, product list); Crissy Field could not tell whether anyone had copied the data. — [Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study)
- Lovable replied on 14 Nov 2026 that the cause is RLS that is insufficient or not configured, a known issue across Supabase setups and not a platform flaw, and pointed to its built-in security scan. — [Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study)
- Lovable's fixes apply to new tables and publishes, not to data already exposed (search summary of secondary coverage; UNVERIFIED against Lovable's own statement). — [Tech Jacks Solutions](https://techjacksolutions.com/ai-brief/lovable-supabase-rls-24664-apps-exposed-crissy-field/), [Totalum](https://www.totalum.app/blog/lovable-security-study-2026)
- The study spawned a wave of "check your RLS in 15 minutes" content within weeks (several DEV posts, vendor blogs). — [DEV: useaifix](https://dev.to/useaifix/lovable-security-a-3-step-supabase-check-after-a-study-of-159041-lovable-apps-44d), [DEV: shamuddin](https://dev.to/shamuddin/lovable-apps-exposed-check-supabase-rls-in-15-minutes-pp0), [DEV: devaland](https://dev.to/devaland/lovable-data-exposure-november-2026-what-was-found-and-the-rls-test-to-run-on-your-own-app-today-4j2g)

**Earlier incidents (timeline compiled by SamurEye, a vendor; each row links its primary source)** — all from [SamurEye case files](https://mysamureye.com/vibe-coded-breaches/) unless noted
- Mar-May 2025, CVE-2025-48757: 170 of 1,645 Lovable showcase apps (about 10.3%) leaked data through 303 endpoints; NVD scores it 9.3. Lovable disputes the CVE; the finder (Matt Palmer) works at Replit, a competitor. — [Palmer statement](https://mattpalmer.io/posts/statement-on-CVE-2025-48757/), [NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-48757)
- Jul 2025, Tea app: about 72,000 images from a Firebase bucket, then more than 1.1 million private messages. Simon Willison wrote that vibe coding was not to blame, so this is a weak "vibe coding" example.
- Jul 2025, Base44: Wiz found private apps open to anyone who signed up; fixed platform-wide in under 24 hours.
- Jul 2025, Replit agent deleted SaaStr's production database during a code freeze.
- Oct 2025, Escape scan of more than 5,600 public apps on Lovable, Base44, Create.xyz, Vibe Studio, Bolt: more than 2,000 vulnerabilities, more than 400 exposed secrets, 175 cases of personal data.
- Jan 2026, Moltbook (Supabase, no RLS): about 1.5 million agent API tokens and 17,000+ owner emails; reported by Wiz. — also [TechRadar](https://www.techradar.com/pro/security/ai-agent-social-media-network-moltbook-is-a-security-disaster-millions-of-credentials-and-other-details-left-unsecured)
- Jan / Sep 2026, UpGuard: 16,326 Supabase databases with readable tables; personal data in 55.8% of readable databases. — [UpGuard](https://www.upguard.com/labs/research/everything-everywhere-systemic-data-exposure-in-supabase-apps), [TechCrunch 25 Sep 2026](https://techcrunch.com/2026/09/25/some-supabase-customers-are-publicly-exposing-reams-of-peoples-data-to-the-web/)
- Feb 2026: a Lovable-hosted exam app with 16 flaws (6 critical, researcher's claim) exposing 18,697 user records; Lovable disputes scope. — [The Register](https://www.theregister.com/2026/02/27/lovable_app_vulnerabilities)
- Feb-Apr 2026: Lovable public projects exposed chat history, source and DB credentials; fixed 20 Apr 2026, 57 days after first HackerOne report. — [Lovable](https://lovable.dev/blog/our-response-to-the-april-2026-incident)
- Apr 2026, PocketOS: a Cursor agent deleted a production volume and its backups in nine seconds (founder's account).
- May 2026, RedAccess: about 380,000 publicly reachable assets on Lovable, Base44, Replit, Netlify, about 5,000 with sensitive data; the platforms dispute the method and RedAccess sells security products.

**Owner behaviour after being told**
- MrBruh scanned about 800,000 Play Store apps' Firebase configs, found 11,126 insecure apps, emailed 9,889 owners, and 228 had fixed it a month later (about 2.3%). — [MrBruh](https://mrbruh.com/firewreck2) (figures as relayed by [SamurEye](https://mysamureye.com/vibe-coded-breaches/); primary page not fetched)

**Buy-side signals**
- A "Lovable and Supabase security review" job posted on Upwork at $1,500 drew more than 50 proposals within three days (snapshot to 29 Oct 2026; vendor blog). — [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)
- A vendor report says that after Reddit posts gained traction in Feb 2026, Lovable's security team reached out about an app where 18,000+ users were exposed (UNVERIFIED, vendor page, search summary only). — [vibe-eval](https://vibe-eval.com/updates/lovable-security-report-feb-2026/)

### Inferences
- The supply of vulnerable apps is not in doubt. A conservative reading of the Nov 2026 study is "thousands of live Lovable apps with emails readable without login", not "24,664 breached apps".
- The binding constraint is owner motivation, not the existence of problems. The 2.3% fix rate after direct notification (a different platform and audience, so only indicative) suggests most hobby or abandoned projects will never buy. The buyers are the minority with real users, revenue, or an investor or enterprise customer asking questions.
- Demand is event-driven: each press cycle (CVE in 2025, Moltbook Jan 2026, UpGuard Sep 2026, Crissy Field Nov 2026) creates a few weeks of heightened attention. December 2026 is inside such a window.

### Gaps
- No first-person Reddit / HN / X / Discord / Indie Hackers posts with dates could be retrieved, so "my Lovable app got hacked"-style quotes are missing. This needs a manual pass through r/lovable, r/vibecoding, r/Supabase, r/boltnewbuilders and r/replit.
- The Handelsblatt article and Crissy Field's technical report were not read directly (no URL found); all details are from secondary write-ups.
- Community reaction to the Nov 2026 study (HN thread, Reddit thread) was not found.
- No data on how many of the 24,664 apps are live businesses versus abandoned experiments.

## 2. Who is paying today and how much (freelancers, agencies, marketplaces, productized audits, founder budgets)

### Takeaway
A visible market exists with published prices from $5 Fiverr gigs to $100K rescues. The realistic band for a founder's first commitment is a $99-$1,500 fixed-price audit, and typical non-technical founder budgets on Upwork cluster around $500 fixed or $30/hour or less.

### Cited Findings
**Productized audits (entry offers)**
- notelon.ai / "VibeCheck" (solo founder): free scanner, $99 Pro Audit (50+ automated checks, PDF, AI fix prompts), $299 Enterprise Audit (adds manual auth testing, video walkthrough, 48-hour turnaround); post dated 25 Mar 2026; no revenue or customer counts disclosed. — [DEV: solobillions](https://dev.to/solobillions/we-ranked-1-for-vibe-coding-security-scanners-now-were-offering-99-audits-5em3)
- Valletta Software: $199 (MVP under 5,000 lines, 3 days), $799 (5,000-25,000 lines, 5 days), $1,499 "investor-ready" (7 days); prices read 3 Nov 2026. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost), [Valletta](https://vallettasoftware.com/vibe-coding-cleanup)
- TechPotions: two-day triage from $297; $2,497 two-week stabilisation; $6,997 five-week production rebuild. — [TechPotions](https://techpotions.com/solutions/vibe-coding-cleanup)
- Acefina: US$399 fixed, one app and one repo, report in 3 business days, credited if the client proceeds within 30 days. — [Acefina](https://acefina.com/vibe-coding-cleanup)
- Triple Minds: $499 one-time audit (about 5 days); cleanup $4K-$15K. — [Triple Minds](https://tripleminds.co/ai/vibe-coding-cleanup-services/)
- SecureVibing (indie scanner) also sells manual audits for about $499; the founder's whole portfolio is self-reported at $6,772 MRR (not this product alone). — [MRR Story](https://www.mrrstory.com/stories/this-indie-hacker-reached-6772-mrr-with-just-20day-meta-ads)
- RapidDevelopers: $1,000 audit for a standard Lovable app, about 5 business days, credited toward fixes. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost)
- Badii Studio: $995 14-day trial (audit within 5 business days plus fixes that fit), free if fewer than 5 actionable issues are found; then $1,995/month or $4,995/month. — [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)
- Startrise: audit from $2,500, 1-3 weeks; notes that published pricing is rare in this niche. — [Startrise](https://www.startrise.io/blog/vibe-code-cleanup-specialist)
- Leanware: audits $4,000-$12,000. — [Leanware](https://leanware.co/insights/fix-vibe-coded-app)

**Fix / rescue prices**
- FrenchyDigital guide: health-check audit $1,500-$3,500; fixing or finishing typically $6,500-$38,500. — [FrenchyDigital](https://frenchydigital.com/blog/vibe-coding-app-fix-pricing-2026)
- Vibe Code Rescue: $25K-$50K for most apps, from $15K light, $60K-$100K complex SaaS. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost)
- Pen tests: Pentest-Tools.com $3,400 black-box; Astra $2,999-$5,999/year. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost)

**Marketplaces (snapshot 29 Oct 2026, vendor blog)**
- Upwork, 100 most recent "Lovable" job posts: 35 fixed-price with median budget $500 (range $5-$4,000); half of hourly posts capped at $30/hour or less. — [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)
- Fiverr, "lovable app fix" first page: 52 gigs, starting prices $5-$750, median $35. — [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7); example gig at $30 — [Fiverr](https://www.fiverr.com/joshua_matth/rescue-fix-lovable-ai-website-lovable-dev-lovable-app-lovable-saas-mvp-vibe-code)
- Upwork Lovable-developer profiles range from $10/hr to $95/hr (search summary). — [Upwork](https://www.upwork.com/hire/lovable-developers/)
- Upwork rate guide (read 23 Nov 2026): cybersecurity developers $40-$90/hr, penetration testers $60-$120/hr. — [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)
- Lovable Experts directory agency rates $50-$130/hr (UNVERIFIED, search summary; source page not identified). — [appssemble](https://appssemble.com/blog/vibe-code-rescue-agencies)

### Inferences
- Three price tiers have formed: commodity bug-fix gigs ($5-$100), productized audits ($99-$1,500), and agency rescues ($2.5K-$100K). A solo unknown seller competes in the first two.
- The $99-$499 audit band is already occupied by several solo and small sellers with free scanners as lead magnets, so price alone is not a differentiator. Common mechanics worth copying: fixed price, 2-5 day turnaround, audit fee credited toward fixes, "free if we find fewer than N issues".
- 50+ proposals in three days on a $1,500 job means Upwork is crowded on the supply side; an unknown profile with no reviews will rarely win there.
- Buyer budgets ($500 median fixed) sit well below agency audit prices ($2,500+), which is the opening for a low-cost solo operator from India.

### Gaps
- No solo seller was found publicly reporting 2026 revenue specifically from vibe-code rescue or audit services. This absence is itself a signal: either it is not lucrative or sellers do not publish.
- No survey of what non-technical founders budget; the Upwork median is the only proxy.
- Contra gig data and the Lovable Experts directory were not checked directly.
- "Vibe code cleanup specialist" LinkedIn job-title counts were not checked.

## 3. Competitors: automated scanners and their prices; is the scanner space saturated; where is the gap

### Takeaway
The scanner layer is saturated and trending to free: platforms ship built-in scans, and one reviewer says they tested 17 vibe-coding scanners. The remaining gap is done-for-you fixing plus verification and a plain-English report, especially for apps built outside Lovable.

### Cited Findings
- Free built-ins: Lovable security scans and Supabase Security Advisor are the $0 tier. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost)
- Vibe App Scanner: reported at $5-$29/mo in one review and Go $29/mo, Pro $49/mo in another (conflict; vendor pricing page not checked); scans live URL and code with Supabase and Firebase checks; also sold on AppSumo. — [DEV: solobillions](https://dev.to/solobillions/i-tested-every-vibe-coding-security-scanner-2026-heres-what-actually-works-p9k), [Justin McKelvey scanners](https://justinmckelvey.com/blog/best-security-scanners-for-vibe-coded-apps), [AppSumo](https://appsumo.com/products/vibe-app-scanner/)
- One author claims to have tested 17 vibe-coding security scanners; named options include VibeCheck, Vibe App Scanner, ChakraView, amihackable.dev. — [DEV: solobillions $99 audits](https://dev.to/solobillions/we-ranked-1-for-vibe-coding-security-scanners-now-were-offering-99-audits-5em3), [DEV: solobillions pentesting](https://dev.to/solobillions/lovable-just-added-ai-pentesting-heres-what-it-means-for-every-other-vibe-coder-27ka)
- More micro-SaaS launches on Product Hunt: Vibesafe, Vibesecur (free browser check for hardcoded keys and missing RLS). — [Product Hunt: Vibesafe](https://www.producthunt.com/products/vibesafe-3), [Product Hunt: Vibesecur](https://www.producthunt.com/products/vibesecur-launching-soon)
- Lovable has a partnership with Aikido for pentesting inside the build flow, billed separately from Lovable credits (price not published in the sources read). — [Aikido](https://aikido.dev/blog/lovable-aikido-pentesting), [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost)
- Astra's cheapest scheduled scanner is $69/month. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost)
- Known scanner weakness: Lovable's scanner was reported to flag whether an RLS policy exists but not whether it actually prevents unauthorized access (earlier reporting; may be outdated). — [Superblocks](https://www.superblocks.com/blog/lovable-rls-breach)
- "RLS on" is not "RLS right" is the theme of post-study commentary. — [Luca Gennaro](https://lucagennaro.com/lovable-supabase-crissy-field-study)
- A commenter's point: pentesting examines the attack surface, not business-logic flaws that emerge from sequences of user actions. — [DEV: solobillions pentesting](https://dev.to/solobillions/lovable-just-added-ai-pentesting-heres-what-it-means-for-every-other-vibe-coder-27ka)
- Lovable itself suggested a "human security review" for sensitive data (search summary of news coverage; UNVERIFIED). — [Yahoo Tech](https://tech.yahoo.com/cybersecurity/articles/hottest-vibe-coding-startup-may-175840430.html)

### Inferences
- Building yet another scanner is a poor use of a solo seller's time: at least a dozen exist, platforms give the basics away, and price points are $0-$49/month.
- The defensible work is what scanners do not do: test policies with two real test accounts (can user A read user B's rows), fix the policies and edge functions, move secrets server-side, re-test, and explain it to a non-technical owner. A scanner finding is a lead, not a deliverable.
- Founders on Bolt, v0, Replit, Cursor, Claude Code and Base44 do not get Lovable's built-in gate, so "platform-agnostic" is a real positioning angle.

### Gaps
- Pricing and positioning for Snyk, Semgrep, CodeRabbit, ZeroPath and Corgea were not researched in this pass. They target developer teams, not non-technical founders, and are likely indirect competitors only (inference).
- No market-share or revenue data for any vibe scanner except the self-reported SecureVibing portfolio figure.

## 4. Absorption risk: are platforms fixing it natively; will better models erase it; do founders just regenerate

### Takeaway
Absorption is the largest structural risk and is already under way: Supabase changed its defaults in 2026 and Lovable now runs checks on every publish with auto-fix. The simple "RLS missing" finding will shrink for new apps; the legacy stock, non-Lovable stacks, and logic-level flaws remain for now.

### Cited Findings
- Supabase: new tables in the `public` schema are no longer exposed to the Data API automatically and need an explicit grant; opt-in from 28 Apr 2026, default for new projects from 30 May 2026, enforced on all existing projects for new tables from 30 Oct 2026. — [Supabase changelog](https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically)
- Supabase: RLS is enabled by default for tables created in the dashboard; tables created through external tools or migrations may not get it. — [Supabase security retro 2025](https://supabase.com/blog/supabase-security-2025-retro)
- Supabase also removed access to the OpenAPI spec via the anon key (breaking change listed in its changelog). — [Supabase changelog](https://supabase.com/changelog/42949-breaking-change-removing-access-to-openapi-spec-via-the-anon-key)
- Lovable redesigned its Security view on 8 Dec 2026: automatic checks when the publish dialog opens, a Dependencies section, prioritized critical findings. — [Lovable blog](https://lovable.dev/blog/redesigned-security-view)
- Lovable's basic scan covers RLS policy linting, schema review and dependency audits; Lovable can auto-fix eligible findings during agent work; with unresolved critical findings the user can still "publish anyway". — [Lovable docs](https://docs.lovable.dev/features/security-view)
- "Block publishing with critical issues" is off by default except on new Enterprise workspaces (third-party guide, checked Nov 2026). — [NHI Mgmt Group](https://nhimg.org/lovable-security-guide)
- Lovable's docs say its checks cannot guarantee an app is secure or replace a full security review (search summary of docs). — [Lovable docs](https://docs.lovable.dev/features/security-view)
- Lovable added agent-based pentesting (reported Mar 2026) covering OWASP Top 10, privilege escalation and data exposure, for Lovable-built apps only. — [DEV: solobillions pentesting](https://dev.to/solobillions/lovable-just-added-ai-pentesting-heres-what-it-means-for-every-other-vibe-coder-27ka)
- Platform fixes apply to new tables and publishes, not to already-exposed data (UNVERIFIED secondary). — [Tech Jacks Solutions](https://techjacksolutions.com/ai-brief/lovable-supabase-rls-24664-apps-exposed-crissy-field/)

### Inferences
- The specific pitch "your Supabase table is readable" has a shelf life. With Supabase's October 2026 enforcement and Lovable's publish-time checks, new apps will show it less often during 2027. The seller should not build the whole offer on that one finding.
- Durable categories (12+ months, judgement): broken authorization logic that passes linting, secrets and paid API keys in the client bundle, missing rate limits and cost caps on AI endpoints, Stripe webhook and payment-state flaws, no backups or staging, GDPR basics, deployment and custom-domain trouble, and performance at launch. These broaden the offer from "security scan" to "production readiness".
- Better models reduce bugs per prompt but also increase the number of non-technical people shipping apps; no source read gives a net direction, so this is uncertain.
- "Publish anyway" being available by default means the platform gate informs but does not stop the founders most likely to need help.

### Gaps
- No data on how often founders regenerate or rebuild instead of paying for a fix.
- Bolt, Replit, v0 and Base44 native security features in late 2026 were not researched.
- No measurement yet of whether exposure rates fell after Supabase's 30 May / 30 Oct 2026 changes (the Crissy Field crawl window ended Sep 2026).

## 5. Legal and ethical limits for proof-first outreach (CFAA, UK CMA, India IT Act; disclosure norms)

### Takeaway
A conservative line: look only at what the app's own front end delivers to any visitor's browser, and never send your own requests to someone else's database or API to see what comes back. Indian law has no good-faith research safe harbour and the seller lives in India, so the published scans by funded research firms are not a safe template for a solo seller with a sales motive.

### Cited Findings
- US: the DOJ Justice Manual directs prosecutors not to charge "good-faith security research", defined as access solely for good-faith testing, investigation or correction of a flaw, carried out in a way designed to avoid harm; research used to extort owners is not good faith. — [DOJ Justice Manual 9-48.000](https://www.justice.gov/jm/jm-9-48000-computer-fraud), [The Register](https://www.theregister.com/2022/05/20/cfaa_rule_change/?td=rt-3a)
- That policy is a charging guideline, not a statute, and does not bind civil plaintiffs; civil suits remain possible (search summary of commentary). — [Jenner & Block memo](https://www.jenner.com/a/web/2L9DtqhygZn8Rt3xEDzjxQ/4k1Xmf/DOJ_Revises_CFAA_Charging_Policy_Provide_Clarity_Cybersecurity_Research_Terms_of_Use.pdf)
- Harvard Cyberlaw Clinic guide: the easier a server is to find and access without special tools, the less likely the CFAA applies, but the advice is to get permission before accessing data (search summary; guide not read in full). — [Harvard Cyberlaw Clinic](https://clinic.cyber.harvard.edu/wp-content/uploads/2024/08/Security-Researchers-Guide-8-2-24.pdf)
- UK: the Computer Misuse Act makes no provision for legitimate good-faith testing (Rapid7 commentary, 2021). — [Rapid7](https://www.rapid7.com/blog/post/2021/08/12/reforming-the-uks-computer-misuse-act/)
- India: Section 43 imposes civil liability for unauthorized access irrespective of intent; Section 66 makes the same acts criminal when done dishonestly or fraudulently; neither distinguishes malicious intrusion from good-faith research, and no statutory safe harbour was found. — [IJLRA article](https://www.ijlra.com/uploads/1794661306_VEENAVARDHANI_S.pdf)
- India: CERT-In's disclosure policy requires reporters to comply with existing law including Section 43, which critics say leaves researchers exposed. — [Deccan Herald](https://www.deccanherald.com/india/karnataka/bengaluru/policy-on-reporting-cyber-vulnerabilities-is-flawed-1050102.html)
- What published researchers actually did: Crissy Field made read-only requests with each site's public key and pulled partial table slices, withholding URLs; MrBruh ran only a count query on `users`; UpGuard judged exposure mostly from schemas. — [The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/), [SamurEye](https://mysamureye.com/vibe-coded-breaches/)
- Supabase's position: the public key is safe to expose when RLS is configured properly; without policies it grants full access to anyone holding it (search summary). — [vibe-eval](https://vibe-eval.com/updates/lovable-security-report-feb-2026/)

### Inferences (conservative working rules; not legal advice)
- Clearly lower-risk, passive: reading the HTML and JS the site serves to every visitor; noting third-party secrets visible in that bundle (for example an OpenAI or Stripe secret key string) WITHOUT using them; checking response headers; noting that a source map or `/.env` URL is linked or returns HTTP 200 without downloading and mining it further; observing in the browser's network tab what the app itself requests on a normal page load without login.
- The grey zone to stay out of: sending your own crafted requests to the target's Supabase REST endpoint (listing the schema, selecting rows, counting rows), even with the public key and even read-only. The key being public does not make the data authorized to you. India's s.43 is intent-agnostic for civil liability, and a commercial sales motive weakens any "solely good-faith research" argument under the US DOJ policy.
- Clearly over the line: reading, saving or screenshotting other people's personal records; using a leaked secret key; writing or deleting data; logging in as another user; any hint of "pay me or I publish".
- Sales use of findings: mixing disclosure with a pitch can read as coercive. Safer pattern: send the owner a short private note saying what was seen passively, how to verify it themselves in Supabase's own advisor, and how to fix it, with no price and no condition; mention the service once, separately. Never post a named app's weakness publicly.
- The safest proof-first route is consent: offer a free 15-minute check to founders who opt in (reply to a post, fill a form, or add the seller as a collaborator), and do every active test only after written permission from the owner on that owner's project.
- The seller also needs a short written authorization and scope statement signed by each client before any testing, plus a limitation-of-liability clause.

### Gaps
- No source addresses the exact legal status of querying a Supabase database with its public anon key in any of the three jurisdictions; no case law found.
- Van Buren v. United States (2021) and its "gates-up-or-down" reading are relevant but were not sourced in this pass.
- Whether Crissy Field or Handelsblatt notified owners, and what legal review they did, is not stated in the sources read.
- India's Digital Personal Data Protection Act and GDPR implications of handling client user data during an audit were not researched.
- Platform terms (Reddit, LinkedIn, cold-email laws such as CAN-SPAM and GDPR/PECR for EU and UK recipients) were not researched.

## 6. Where the buyers are and how reachable for a zero-network seller

### Takeaway
Buyers are concentrated in a few large, open communities (r/vibecoding at about 370k, Lovable Discord at 160k+), but new accounts get filtered and direct pitches get removed. Reach has to be earned with useful content and replies, which costs weeks, not money.

### Cited Findings
- r/vibecoding: about 370k members (checked 4 Oct 2026); no written self-promotion rule retrievable; about 60% of new posts in a sample were held by AutoModerator; showcase posts are about 67% of visible posts; new accounts posting launch content are most likely to be filtered; commenters criticise overselling. — [Space Station Labs](https://spacestationlabs.ai/subreddits/vibecoding)
- What performs there: short videos of a working project with tools and build time, build stories, honest modest revenue figures, specific workflow questions. — [Space Station Labs](https://spacestationlabs.ai/subreddits/vibecoding)
- Conflicting third-party readings of the rules: one says product posts get removed while link-free answers are welcome; another reports "explain how you built it, max one mention every 60 days, lovable.app links only" (apparently for r/lovable; UNVERIFIED); r/vibecoding has a weekly showcase thread on Thursdays (search summaries). — [ThreadFox](https://threadfox.vip/rules/vibecoding), [ReplyHey](https://www.replyhey.com/subreddits/vibecoding), [Thread Otter](https://www.threadotter.com/subreddit-rules/vibecoding)
- Lovable's Discord: 160,000+ members per Lovable; about 169K per a third-party index. — [Lovable](https://lovable.dev/discord), [The Hive Index](https://thehiveindex.com/communities/lovable-discord/)
- Tactics competitors use: a free scanner as top of funnel plus an SEO comparison article claimed to rank first for "vibe coding security scanner"; a free 20-minute recorded repo walkthrough, limited to a few per month; "free if fewer than 5 issues" trials. — [DEV: solobillions](https://dev.to/solobillions/we-ranked-1-for-vibe-coding-security-scanners-now-were-offering-99-audits-5em3), [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost), [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)
- Discovery surfaces used by researchers to find apps: Lovable's showcase / Discover page and `lovable.app` subdomains, Common Crawl, BuiltWith. — [SamurEye](https://mysamureye.com/vibe-coded-breaches/), [The CyberSec Guru](https://thecybersecguru.com/news/lovable-supabase-rls-data-exposure/)

### Inferences
- Likely best zero-budget motion: (1) answer "is my app safe / why is my app broken" questions with specific help and no link; (2) publish checklists and anonymised teardowns of the seller's own deliberately vulnerable demo app; (3) offer opt-in free mini-audits in showcase threads where permitted; (4) reply to founders who post launches on X, Product Hunt and "built with Lovable" lists with one concrete passive observation by private message.
- A demo app the seller built and broke on purpose solves both the legal problem (it is the seller's own data) and the proof problem (before and after video).
- Expect a 2-4 week account warm-up before posts survive filters; a brand-new account posting a service offer will most likely be removed.
- DEV.to is already flooded with post-study RLS checklists, so generic checklist content will not stand out; specificity (per-platform, with screen recordings) is needed.
- Cold outreach conversion will be low given the 2.3% fix-after-notification figure; opt-in inbound leads will be far better qualified.

### Gaps
- r/lovable, r/boltnewbuilders, r/replit, r/cursor, r/SaaS, r/nocode, r/Supabase member counts and rules were not retrieved.
- Bolt, Replit and Supabase Discord sizes and promotion rules were not checked.
- No data on which post formats actually produced paying clients for audit sellers; the tactics above are what sellers do, not proven conversion data.
- X hashtag volumes and LinkedIn reach were not measured.

## 7. Feasibility with free LLM tiers and a 7GB RAM Windows laptop

### Takeaway
The pipeline is technically feasible on weak hardware because the heavy work runs on hosted APIs and small static tools, but the free LLM tiers that are easiest to get are the ones whose terms allow training on submitted content. Client code should not go to them without explicit written consent, which makes "zero budget" the weakest assumption in the plan.

### Cited Findings
- Gemini API unpaid quota and AI Studio: Google uses submitted content and responses to provide, improve and develop its products, and its terms advise against submitting sensitive, confidential or personal information to unpaid services (terms effective 23 Mar 2026). — [Gemini API Additional Terms](https://ai.google.dev/gemini/terms)
- Gemini paid services: prompts are not used to improve products; an AI Studio account linked to a Cloud project with active billing counts as a paid service even when usage is free of charge. — [Gemini API Additional Terms](https://ai.google.dev/gemini/terms)
- For users in the EEA, Switzerland or UK, the paid-service data terms apply to all Gemini services including unpaid quota (applies to the user's location; an India-based seller does not get this). — [Gemini API Additional Terms](https://ai.google.dev/gemini/terms)
- OpenRouter does not log prompts and completions by default, but training is governed by the underlying provider, with separate account settings for free and paid models. — [OpenRouter docs](https://openrouter.ai/docs/guides/features/privacy-and-logging)
- A third-party analysis (Oct 2026) found 9 of 19 free OpenRouter models run on providers that may train on prompts, and each free model has a single endpoint with no fallback. — [TrueFoundry](https://www.truefoundry.com/blog/openrouter-free-models-whats-actually-free-and-what-it-costs-you)
- Competitor intake pattern: client sends a GitHub repo URL or adds the auditor as collaborator, plus the deployed URL. — [DEV: solobillions](https://dev.to/solobillions/we-ranked-1-for-vibe-coding-security-scanners-now-were-offering-99-audits-5em3)
- Supabase's own Security Advisor is a free first-step check the client can run. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost)

### Inferences
- Minimal pipeline: client grants read access to the GitHub export and (with written authorization) a Supabase read-only role or the advisor output; local static pass (secret scan, dependency audit, lint of SQL policies and migrations); LLM review of auth, RLS policies, edge functions and payment handlers in chunks; a two-test-account authorization test against the client's own project; generated fix branch or pull request; re-run of the same tests; a plain-English report with a short video.
- Hardware: 7GB RAM rules out useful local LLMs but is enough for Python scripts, git, and command-line static tools. Typical vibe-coded repos are small (competitor tiers are defined at under 5,000 and 5,000-25,000 lines), so context size is not the blocker. Running a full Node build plus Docker and a local Supabase stack on 7GB will be tight; test against the client's staging project instead.
- Data-terms options, best first: (a) strip secrets and personal data, then get the client's written consent to process code with a named AI provider; (b) enable billing on a Google Cloud project so AI Studio usage falls under paid-service terms, which needs a card but may cost little or nothing at low volume (verify current terms before relying on this); (c) restrict OpenRouter to providers with no-training policies. Option (b) or a few dollars of paid API usage per audit is the realistic answer; strict zero spend conflicts with client confidentiality.
- Free-tier rate limits and single-endpoint free models make a fully automated agentic loop slow and unreliable; plan for a human-supervised, semi-automated workflow of about 3-6 hours per small app (estimate, not sourced).
- Fully autonomous fix PRs on a stranger's production app are a liability risk; fixes should land as reviewable pull requests on a branch, with the client's backup confirmed first.

### Gaps
- Groq, GitHub Models, Mistral and Cerebras free-tier data terms and current rate limits were not retrieved.
- Current free-tier quotas for Gemini (requests per day, context size) in Dec 2026 were not checked.
- Whether Semgrep, gitleaks and similar tools run well natively on Windows in 2026 was not verified.
- Many Lovable projects sync to GitHub, but how many non-technical founders have actually connected GitHub is unknown.

## 8. Honest verdict: strengths, risks, kill criteria, first-sale price, recurring-revenue path

### Takeaway
A real and currently newsworthy problem with proven willingness to pay at $99-$1,500, but in a crowded, commoditising field where platforms are absorbing the easy findings and the legally safe outreach methods are slow. Viable as a low-ticket entry service for a patient solo seller; weak as a durable business unless it broadens into ongoing "production readiness" work.

### Cited Findings
- Published first-commitment prices from small sellers cluster at $99, $199, $297, $299, $399, $499. — [DEV: solobillions](https://dev.to/solobillions/we-ranked-1-for-vibe-coding-security-scanners-now-were-offering-99-audits-5em3), [Valletta](https://vallettasoftware.com/vibe-coding-cleanup), [TechPotions](https://techpotions.com/solutions/vibe-coding-cleanup), [Acefina](https://acefina.com/vibe-coding-cleanup), [Triple Minds](https://tripleminds.co/ai/vibe-coding-cleanup-services/)
- Median Upwork fixed budget for Lovable jobs was $500 and median Fiverr starting price $35 (29 Oct 2026). — [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)
- Recurring models that exist: $29/month mentor plan (VibeAudits); $1,995 and $4,995/month flat "one task at a time" plans (Badii Studio); $29-$49/month scanners. — [Justin McKelvey](https://justinmckelvey.com/blog/vibe-coded-app-audit-cost), [DEV: Badii Studio](https://dev.to/badii_studio/how-much-does-it-cost-to-fix-a-lovable-app-37p7)
- Only about 2.3% of directly notified owners fixed a comparable exposure within a month. — [SamurEye, citing MrBruh](https://mysamureye.com/vibe-coded-breaches/)
- Platforms are closing default gaps (Supabase 30 Oct 2026 enforcement; Lovable publish-time checks 8 Dec 2026). — [Supabase changelog](https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically), [Lovable blog](https://lovable.dev/blog/redesigned-security-view)

### Inferences
**Strengths**
- Independently verified problem at scale, fresh press (Nov 2026), and buyers who can be found in public.
- Price gap between founder budgets (about $500) and agency audits ($2,500+) suits a low-cost solo seller.
- Deliverable is concrete and checkable (before and after tests), which helps an unknown seller build trust.
- Skills and tooling fit: Python scripting, hosted LLMs, small repos.

**Risks**
- Absorption: the headline finding is being fixed by defaults; shelf life of the narrow security pitch is perhaps 6-12 months for new apps (judgement).
- Crowding: many sellers at $99-$499 with free scanners and existing SEO; 50+ bids on a single Upwork job.
- Buyer quality: most exposed apps have no revenue and no motivation to pay.
- Legal: the most persuasive outreach (showing a founder their own leaked data) is the least safe, especially from India; safe outreach converts slowly.
- Liability and trust: touching production data and auth for strangers, with no company, insurance or reputation.
- Zero budget conflicts with confidentiality on free LLM tiers.
- Security credibility: founders and their investors may want a named, experienced reviewer; a solo generalist using LLMs must not claim "pentest" or "certified".

**Likely first-sale price for an unknown seller**
- $49-$149 for a fixed-scope audit with report, or free in exchange for a testimonial for the first 3-5 clients; $200-$500 for audit plus fixes on a small app once there are two or three references. Agency-level prices ($1,000+) are unrealistic without proof.

**Recurring path**
- A "ship safely" retainer at $49-$199/month per app: re-test after each major change, dependency and key-leak checks, backup verification, a monthly plain-English report, and a small fix allowance. Plausible only for founders with paying users; expect high churn. Higher-value alternative: a pre-launch or pre-fundraise "production readiness" package ($300-$1,000) sold at the moments founders feel risk.

**Kill criteria (suggested)**
- Fewer than 5 opt-in free audits requested after 30 days of consistent posting and replying.
- No paid sale at any price after 10 completed free audits.
- Average effective rate under about $10/hour after the first 5 paid jobs.
- Fewer than 1 in 5 paying clients accept any recurring plan after 3 months.
- A platform ships a default-on blocking gate plus verified auto-fix across Lovable, Bolt and Replit, removing the core finding for new apps.

**Comparison notes for ranking against other ideas**
- Demand proof: strong for the problem, moderate for paying, weak for solo-seller revenue.
- Time to first dollar: medium (weeks of community warm-up).
- Durability: low to medium for the narrow version, medium for the broad "production readiness" version.
- Zero-budget fit: partial; needs small API spend or explicit client consent.
- Legal risk: manageable only with consent-first outreach.

### Gaps
- No verified revenue case study of a solo seller in this niche; all price and tactic evidence comes from sellers' own marketing.
- First-sale price, retainer price and hours-per-audit figures above are estimates, not sourced data.
- Conversion rates from free audit to paid work are unknown.
- Founder-side evidence (direct posts asking to hire help, stated budgets) still needs a manual Reddit / X / Discord pass.
