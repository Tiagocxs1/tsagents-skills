# Monitored experts

Registry of individual experts whose public output feeds the curation sweep.
Seeded 2027-01-01 from two lists supplied by Tiago, plus the method creators
those communities follow:

- OneLittleWeb, "Top 50 SEO Experts in 2026" — note the methodology before
  trusting the order: 60% of the score is followers/reach, 20% authority,
  20% online presence. It is a visibility ranking, not an evidence ranking.
  The page text exposed ranks 1–10; ranks 11–50 are pending extraction from
  the rendered table and must not be guessed.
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

## OneLittleWeb top 50 (ranks 1–10 confirmed 2027-01-01)

| Rank | Expert | Initial tier | Identity verified |
|---|---|---|---|
| 1 | Neil Patel | B | Pending |
| 2 | Jason Hennessey | B (local SEO) | Pending |
| 3 | Craig Campbell | A (grey/black-hat monitor) | Pending |
| 4 | Brian Dean | B | Pending |
| 5 | Rand Fishkin | A | Pending |
| 6 | Barry Schwartz | A (already layer 4) | Pending |
| 7 | Eric Siu | C | Pending |
| 8 | Aleyda Solis | A (already layer 4/6) | Pending |
| 9 | Matt Diggity | B (affiliate) | Pending |
| 10 | Nathan Gotch | A (AEO/GEO) | Pending |
| 11–50 | Pending extraction from the rendered table | — | — |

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
