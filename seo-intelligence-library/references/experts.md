# Monitored experts

Registry of individual experts whose public output feeds the curation sweep.
Seeded 2027-01-01 from two lists supplied by Tiago, plus the method creators
those communities follow:

- OneLittleWeb, "Top 50 SEO Experts in 2026" — note the methodology before
  trusting the order: 60% of the score is followers/reach, 20% authority,
  20% online presence. It is a visibility ranking, not an evidence ranking.
  The full 50-row table was extracted from the rendered page on 2027-01-01.
- Plerdy, "25 Best SEO Experts in India" — agency/PPC-heavy list with
  promotional copy; treat every claim about a person as unverified until
  their own public output confirms it.

## Rules

1. **Public professional output only.** Official sites, blogs, newsletters,
   podcasts, YouTube, GitHub, and public professional profiles (X, LinkedIn,
   Instagram). No private groups, no paywall bypass, no leaked paid courses,
   no personal (non-professional) data.
2. **Free knowledge means publicly free.** Free guides, tools, templates,
   talks, and posts are catalogued; paid material is only noted as existing.
3. **Subdomain and site mapping is passive OSINT.** Public certificate
   transparency and DNS records, plus links the expert publishes. Never probe
   for vulnerabilities or access non-public areas.
4. **Grey/black-hat output is monitored to learn and to reject, never to
   apply.** CTR manipulation, parasite SEO, expired-domain redirect chains,
   indexing-API quota rotation, and similar tactics go to `rejected.md` with
   the risk stated. They are never used on TS Digitais client sites.
5. **A post is a trigger, not evidence.** Anything promising enters
   `inbox.md` and passes the normal triage in `../SKILL.md`.

## Identity verification checklist (per expert)

- [ ] Official site and whois/ownership signals consistent with the person
- [ ] Subdomains and other sites they run (public CT/DNS + published links)
- [ ] Blog / newsletter with RSS or archive
- [ ] YouTube channel, podcast, GitHub
- [ ] X, LinkedIn, Instagram professional profiles (verified against links
      from the official site, not search results alone)
- [ ] Free resources: guides, tools, templates, free courses, talks
- [ ] Observed posting cadence per channel (measured, not claimed)
- [ ] Signal tier assigned from output quality, not follower count

## Monitoring tiers

- **Tier A — daily feed:** publishes method, data, or tests frequently.
- **Tier B — weekly sweep:** regular output, lower signal density.
- **Tier C — monthly/archive:** mostly promotional, PPC, or agency content;
  checked for free resources and occasional method posts.
Tiers below are initial priorities, revised after identity verification and
one month of observed output.

## OneLittleWeb top 50 (full table extracted 2027-01-01)

Rank is the table's final-score order; it differs from the follower-count
top 10 highlighted in the article text. Website and X handle are as listed
on the page and still require identity verification against the expert's
official site before use.

| Rank | Expert | Website | Specialty | Tier | X |
|---|---|---|---|---|---|
| 1 | Neil Patel | neilpatel.com | Content marketing & SEO at scale | B | x.com/neilpatel |
| 2 | Rand Fishkin | sparktoro.com | Audience research, SEO strategy | A | x.com/randfish |
| 3 | Barry Schwartz | rustybrick.com | Search news & Google updates | A | x.com/rustybrick |
| 4 | Brian Dean | — | Link building & SEO training | B | x.com/BrianEDean |
| 5 | Craig Campbell | craigcampbellseo.com | Grey/black-hat practice (monitor/reject) | A | x.com/craigcampbell03 |
| 6 | Lily Ray | lilyray.nyc | E-E-A-T, algorithm updates | A | x.com/lilyraynyc |
| 7 | Aleyda Solis | aleydasolis.com | International SEO | A | x.com/aleyda |
| 8 | Mike King | ipullrank.com | Technical SEO & content strategy | A | x.com/iPullRank |
| 9 | Ann Smarty | Smarty.Marketing | Content & link building | B | x.com/seosmarty |
| 10 | Glenn Gabe | gsqi.com | Algorithm updates & recoveries | A | x.com/glenngabe |
| 11 | Jason Hennessey | hennessey.com | Local SEO, law firm marketing | B | x.com/jasonhennessey |
| 12 | Wil Reynolds | — | Big data, SEO & paid search | B | x.com/wilreynolds |
| 13 | Stephan Spencer | stephanspencer.com | Enterprise SEO | B | x.com/sspencer |
| 14 | Cyrus Shepard | zyppy.com | On-page & internal linking, tests | A | x.com/CyrusShepard |
| 15 | Marie Haynes | mariehaynes.com | Site quality, penalties | A | x.com/Marie_Haynes |
| 16 | AJ Ghergich | — | Technical SEO | B | x.com/SEO |
| 17 | Eric Enge | pilotholding.com | Enterprise/technical SEO | B | x.com/ericenge |
| 18 | Loren Baker | foundationdigital.com | Search publishing | B | x.com/lorenbaker |
| 19 | Eric Siu | singlegrain.com | Growth marketing | C | x.com/ericosiu |
| 20 | Matt Diggity | diggitymarketing.com | Affiliate SEO | B | x.com/MattDiggitySEO |
| 21 | Ryan Stewart | rsc.llc | Growth marketing | C | x.com/ryanwashere |
| 22 | Tim Soulo | — (Ahrefs) | Content-led growth | B | x.com/timsoulo |
| 23 | Joy Hawkins | sterlingsky.ca | Local SEO | A | x.com/JoyanneHawkins |
| 24 | Pedro Dias | pedrodias.net | Technical SEO, ex-Google | B | x.com/pedrodias |
| 25 | Dixon Jones | — (Inlinks) | Entity SEO & link analysis | B | x.com/DixonJones |
| 26 | Nathan Gotch | rankability.com | AEO/GEO, agency systems | A | x.com/nathangotch |
| 27 | Ross Hudgens | siegemedia.com | Content-led SEO, digital PR | B | x.com/RossHudgens |
| 28 | Vanessa Fox | vanessafox.com | Search analytics, ex-Google | B | x.com/vanessafox |
| 29 | Gary Illyes | — (Google) | Crawling/indexing, Google comms | A | x.com/methode |
| 30 | Joost de Valk | — (Yoast) | WordPress SEO | B | x.com/yoast |
| 31 | Evan Bailyn | firstpagesage.com | Thought leadership, GEO | C | x.com/evanbailyn |
| 32 | Gael Breton | authorityhacker.com | AI, affiliate SEO | B | x.com/gaelbreton |
| 33 | Jason Barnard | kalicube.com | Entity SEO, Brand SERPs | B | x.com/jasonmbarnard |
| 34 | Bastian Grimm | bastiangrimm.com | International & technical SEO | B | x.com/BastianGrimm |
| 35 | Kristina Azarenko | marketingsyrup.com | Technical SEO, migrations | B | x.com/KristinaAzarenko |
| 36 | Jeremy Moser | userp.io | Link building, digital PR | C | x.com/jeremymoser |
| 37 | Bill Hartzer | hartzer.com | Technical SEO & domains | B | x.com/billhartzer |
| 38 | Kevin Indig | kevin-indig.com | Growth, product-led SEO | A | x.com/Kevin_Indig |
| 39 | Julie Joyce | linkfishmedia.com | Link building | C | x.com/juliejoyce |
| 40 | Barry Adams | newsseo.io | News SEO | B | x.com/polemicdigital |
| 41 | Andrew Shotland | localseoguide.com | Local SEO | B | x.com/localseoguide |
| 42 | Cindy Krum | mobilemoxie.com | Mobile & entity SEO | B | x.com/MobileMoxie |
| 43 | Eli Schwartz | productledseo.com | Product-led SEO | B | x.com/EliSchwartz |
| 44 | Jamie Indigo | — | Technical SEO, log analysis | B | x.com/jamieindigo |
| 45 | Matthew Woodward | linksthatrank.com | Link building | C | x.com/MattWoodwardUK |
| 46 | Dr. Pete Meyers | — (Moz) | Algorithm tracking, data science | A | x.com/drpete |
| 47 | Patrick Stox | patrickstox.com | Technical SEO (Ahrefs) | A | x.com/patrickstox |
| 48 | Mark Webster | authorityhacker.com | AI, affiliate SEO | B | x.com/markwebster |
| 49 | Areej AbuAli | womenintechseo.com | Technical SEO, community | B | x.com/areej_abuali |
| 50 | Britney Muller | britneymuller.com | ML/AI for SEO | B | x.com/BritneyMuller |

Identity verification: pending for all 50.

## Plerdy — 25 SEO experts in India (extracted 2027-01-01)

Neil Patel and Dr. Tuhin Banik overlap with the lists above/below and are
registered once. The rest start at tier C until their own output shows
method-level signal worth promoting.

Sorav Jain · Vivek Sharma · Ashkar Gomez · Shahid Shahmiri · Mandeep Singh ·
Somesh Tripathi · Dr. Tuhin Banik (tier A, AI-SEO/NLP) · Suresh Chaudhary ·
Piyush Shah · Rahul Jain · Rahul Yenurkar · Navneet Singh ·
Shailendra Kadulkar · Arman Mathur · Jaikishan R. · Ajay Mandal ·
Rajbir Singh · Gurwinder Singh · Harpreet Munjal · Peeyush Dubey ·
Anand Kumar Jha · Taranjit Kaur · Pradeep Tiwari · Akash Chowdhury

Identity verification: pending for all.

## Method creators the communities follow (added by Tiago, 2027-01-01)

| Expert | Known for | Initial tier | Identity verified |
|---|---|---|---|
| Koray Tuğberk GÜBÜR | Holistic SEO, topical authority, semantic content networks, patent-based reasoning | A | Pending |
| Craig Campbell | Grey/black-hat practice: CTR manipulation, expired domains, parasite SEO — monitor/reject only | A | Pending |
| Kyle Roof | PageOptimizer Pro, isolated algorithm tests | A | Pending |
| Dr. Tuhin Banik (ThatWare) | AI-SEO, NLP, knowledge graphs, automation | A | Pending |
| Harsh Agrawal (ShoutMeLoud) | Blogging/affiliate monetization at scale | B | Pending |
| Deepak Kanakaraju | Digital marketing training, content/affiliate systems | C | Pending |
| Bill Slawski (SEO by the Sea) | Google patent analysis (Reasonable Surfer, phrase-based indexing, Navboost) | A | Pending |

## Raw sources behind the tactics

- **BlackHatWorld** (public sections: Black Hat SEO, My Journey) — journey
  diaries show what was tried and what got punished. Public reading only;
  tactics extracted go through triage and usually to `rejected.md`.
- **Search Engine Roundtable** comments — real-time anomaly reports during
  silent updates (already layer 4).
- **Google patents** via Bill Slawski / SEO by the Sea and the patents
  themselves — a patent describes a possible system, not proof Google uses
  it as written; label accordingly.
- **Telegram** — public channels only. Private/closed groups are out of
  scope; no joining under false pretenses, no scraping private content.
- **X #TechSEO / #pSEO** — indie developers building in public: SERP
  scraping code, nested schema, Search Console automation.

## Underground / black-hat operators (added 2027-01-01)

Monitored to understand what competitors in aggressive niches (iGaming,
loans, pharma, adult) are doing, to defend client assets, and to keep
`rejected.md` current. Never a source of tactics to apply. Only their
public output is tracked; closed circuits (paid forum areas such as
BlackHatWorld Jr. VIP, private Telegram groups) stay out of scope unless
Tiago himself holds legitimate access and chooses to share summaries.

| Operator | Known for | Tier | Identity verified |
|---|---|---|---|
| Charles Floate | Parasite SEO, aged/expired domains, iGaming, "money hat" | A | Pending |
| Terry Kyle | Large-scale PBNs for iGaming (historical), public tests, Black Hat Day | A | Pending |
| James Dooley | Rank-and-rent, lead generation, parasite SEO, iGaming affiliate | A | Pending |
| Kasra Dash | Aggressive SEO, parasite/GEO, recovery case studies | B | Pending |
| Joshua George (ClickSlice) | Parasite SEO guides, AEO/GEO, Reddit visibility | B | Pending |
| Daryl Rosser (Lion Zeal) | PBNs, pay-per-lead affiliate, agency scaling (verify current activity) | B | Pending |
| Edward Sturm | AI SEO, parasite/aged-domain cashflow content | B | Pending |
| Julian Goldie | AI content at scale, parasite distribution | B | Pending |
| BlackHatWorld journey posters (public threads) | Churn-and-burn diaries: PBNs, GSA blasts, multi-parasite SERP domination, subdomain takeover sightings | A (threads) | Handles registered only after a thread is verified in a sweep |

### Tool ecosystems (public changelogs and vendor posts only)

Link automation and markets: GSA Search Engine Ranker, XRumer, ScrapeBox,
RankerX, Money Robot, Sape / SerpZilla. Browser automation: ZennoPoster,
Browser Automation Studio. Scraping/keywords: A-Parser, Key Collector.
Cloaking/traffic filtering: Adspect, JustCloakit, TrafficShield. Click
manipulation: SerpClix, CTR Booster. A vendor changelog is a signal of
what operators are doing, not an endorsement or a how-to.

### Events where this circuit speaks publicly

Black Hat Day (Chiang Mai), Chiang Mai SEO Conference, SEO.Domains
Mastery Summit. Public slides, recaps, and interviews only; off-record
sessions are not reconstructed from leaks.

### Tactic taxonomy tracked for rejection and defense

Multi-parasite SERP domination; CTR/Navboost manipulation with residential
proxies and headless browsers; cloaking and cloaked redirects on aged or
expired domains; LLM seeding (structured mentions across Reddit, YouTube,
directories to force AI citations); subdomain takeover via dangling DNS;
negative SEO including DMCA takedown abuse. Defensive uses that ARE
allowed for clients: dangling-DNS/CNAME audits of their own domains,
brand SERP and parasite monitoring, and documenting competitor tactics
with evidence.
