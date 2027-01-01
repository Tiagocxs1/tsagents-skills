# Monitored sources

Registry for the weekly curation sweep. Sources are layered by what they can
prove: a lower layer can trigger an investigation, but only a higher layer
(official documentation, published method, or our own reproduction) can
support a card in `quick-wins.md`.

`Last checked` is updated only when the source was actually opened and read
during a sweep — never copied from a previous registry entry.

## Layer 1 — Official (validates or kills a technique)

| Source | What to extract | Last checked |
|---|---|---|
| Google Search Central documentation, blog, and changelog | Policy, ranking/indexing behavior, Search Console features | Pending first sweep |
| Google Search Status Dashboard | Confirmed core/spam update windows for interpreting traffic moves | Pending first sweep |
| Bing Webmaster Tools and blog | IndexNow, Bing AI visibility reporting, Copilot citation inputs | Pending first sweep |
| AI crawler documentation (OpenAI, Anthropic, Perplexity, Google-Extended) | Which bots exist, what robots.txt controls, what it does not | Pending first sweep |
| schema.org and web.dev | Structured-data vocabulary, Core Web Vitals definitions | Pending first sweep |

## Layer 2 — Evidence and experiments (published method)

| Source | What to extract | Last checked |
|---|---|---|
| SearchPilot | Controlled SEO split tests | Pending first sweep |
| Zyppy / Cyrus Shepard | Title, CTR, and citation-factor tests | Pending first sweep |
| Ahrefs, Semrush, SISTRIX, SE Ranking, Moz studies | Large-sample studies — always check sample and method before citing | Pending first sweep |
| GEO research literature (e.g. arXiv 2311.09735) | What generative engines actually reward, per experiment | 2027-01-01 (cited in GEO-001) |
| GSQi / Glenn Gabe, Marie Haynes, Lily Ray | Algorithm-update and quality analysis | Pending first sweep |
| Kevin Indig (Growth Memo), Detailed / Glen Allsopp, iPullRank | Data-backed strategy and practitioner research | Pending first sweep |

## Layer 3 — Playbooks and repositories (procedure ready; audit before reuse)

| Source | What to extract | Last checked |
|---|---|---|
| `coreyhaines31/marketingskills` (Corey Haines) | seo-audit, ai-seo, programmatic-seo, marketing-loops playbooks | 2027-01-01 |
| SEO Toolkit and `claude-seo` derivatives | Skills, scripts, agents, free alternatives — verify origin, license, and code before reusing anything; some copies are ports with unclear licensing | 2027-01-01 |
| SEO / AEO / GEO playbooks with CLI/API/tests | Executable procedure design; audit code and claims first | Pending first sweep |
| `TraceCohenTech/ai-seo-playbook` | GSC scripts, matched-control measurement, false-win protection | 2027-01-01 |
| `discoveredlabs/awesome-aeo-seo-tools` | Directory of free/open-source AEO and SEO tools | 2027-01-01 |
| `ZensInk/awesome-open-source-seo`, `teles/awesome-seo`, `serpapi/awesome-seo-tools`, `i365dev/awesome-seo` | Sister directories for tool discovery | 2027-01-01 |
| `AntifragileTech/antifragile-seo` | GSC regex filters, intent segmentation, opportunity investigations | 2027-01-01 |
| `Mahad-007/seo-aeo-playbook` | Rules rated by evidence strength, with source list | 2027-01-01 |
| `team-listnr/OpenAEO` | Diagnosis scripts (traffic drops, AEO measurement) | 2027-01-01 |
| `FaizanKhanani/website-growth-playbook` | Checklists tied to official documentation | 2027-01-01 |
| `GetBelki/SEO-GEO-Playbook` | Sourced knowledge base that records where sources disagree | 2027-01-01 |

## Layer 4 — Curation and news (discovery, not evidence)

| Source | What to extract | Last checked |
|---|---|---|
| Search Engine Roundtable | Fast reporting of tests, volatility, and Google statements | Pending first sweep |
| Search Engine Land, Search Engine Journal | Daily coverage and analysis | Pending first sweep |
| SEOFOMO (Aleyda Solis) | Weekly roundup of news, guides, and tools | Pending first sweep |
| Core Updates (Mark Williams-Cook), SEO Notebook (Steve Toth) | Practitioner commentary and testable tactics | Pending first sweep |

## Layer 5 — Community (inbox triggers only)

Viral "hack" posts on X, LinkedIn, Instagram, and Facebook; Reddit
(r/SEO, r/TechSEO); Hacker News; agency forums; BlackHatWorld public
sections (Black Hat SEO, My Journey); X #TechSEO / #pSEO build-in-public
posts; public Telegram channels only (private groups are out of scope).
Individual experts are registered in `experts.md`. A social post is never
the cited source of a card. It only starts the investigation recorded in
`inbox.md`; the card cites the primary source and our reproduction.
Grey/black-hat tactics found here are monitored to learn and to reject —
never applied to client sites.

## Layer 6 — Local search and TS Digitais markets

| Source | What to extract | Last checked |
|---|---|---|
| Whitespark, BrightLocal, Sterling Sky, Moz local search survey | Local ranking factors and Google Business Profile practice | Pending first sweep |
| Aleyda Solis / LearningSEO | Spanish-market and international SEO practice | Pending first sweep |

Portuguese and Spanish query patterns must be adapted and tested per client
language; English regex starters do not transfer automatically (see GSC-002).
