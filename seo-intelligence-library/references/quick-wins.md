# SEO / AEO / GEO Quick Wins — Evidence-led playbook

A curated library of repeatable investigations. "Hack" means a useful workflow shortcut, not a ranking loophole. Tactics are candidates to test, not guarantees.

## Status labels

- **Documented** — behavior or limitation is described in official platform documentation.
- **Practitioner method** — a repeatable workflow published by a practitioner; results are not independently guaranteed.
- **Hypothesis** — plausible idea requiring validation on the client's own data.
- **Retired** — outdated, disproven, or policy-incompatible.

## Index

| ID | Tactic | Status | Confidence | Cost |
|---|---|---|---|---|
| GSC-001 | Long conversational queries already generating impressions | Practitioner method | Medium | Free |
| GSC-002 | Question-shaped queries | First-party data mining | Medium | Free |
| GSC-003 | Branded vs non-branded demand | First-party data analysis | High | Free |
| GSC-004 | Striking-distance queries and pages | Practitioner method | Medium | Free |
| GSC-005 | High impressions, weak CTR | First-party data analysis | Medium | Free |
| GEO-001 | Answer-engine citation baseline | Hypothesis-driven measurement | Medium (method) / Low (effect) | Free manual |
| TECH-001 | Crawl/indexability before more content | Technical diagnostic | High | Free |
| CONTENT-001 | Evidence-led page refresh | Content maintenance | Medium | Free |

Cards awaiting triage live in `inbox.md`; rejected or retired ideas live in
`rejected.md`; monitored sources live in `sources.md`.

---

## GSC-001 — Discover long conversational queries already generating impressions

**Type:** Practitioner method / first-party data mining  
**Cost:** Free with access to the client's Google Search Console  
**Best for:** Sites with enough query impressions and pages already appearing in Google Search.

### Procedure

1. Open the correct Search Console property.
2. Go to **Performance → Search results**.
3. Select a sufficiently long, completed date range (start with 3 months; extend for low-volume sites).
4. Add filter → **Query → Custom (regex) → Matches regex**.
5. Paste:

```regex
^(\S+\s+){7,}\S+$
```

6. This matches queries containing **at least 8 whitespace-separated tokens**: seven token/whitespace groups followed by a final token.
7. Export the result. Review impressions, clicks, CTR, average position, query relevance, and the landing page where available.
8. Identify queries that are relevant to the business and have meaningful impressions but weak clicks or an unclear page-level answer.
9. Inspect the destination page. If it genuinely fails to answer the query, add a useful, direct answer in the appropriate section. Do not add an FAQ merely to repeat keywords.
10. Record the baseline and recheck after the page has had time to be recrawled and accumulate comparable data.

### Interpretation

- These are **Google Search queries**, not proof of prompts typed into ChatGPT, Gemini, or another AI assistant.
- Long queries can be questions, but can also be detailed commercial searches, fragments, or navigational searches.
- High impressions + low clicks can reflect position, SERP features, query ambiguity, brand awareness, device, or intent mismatch—not necessarily missing content.
- Search Console omits some anonymized queries; the visible export is not the full demand universe.
- Do not promise a GEO improvement. This is a way to discover language and unmet informational needs from organic search data.

### Agent output

Create a review queue with: query, clicks, impressions, CTR, average position, landing page, intent, page-answer gap, recommended edit, confidence, and follow-up date.

**Sources:**  
- Google Search Console performance report: https://support.google.com/webmasters/answer/7576553  
- Google Search Console regex filters: https://support.google.com/webmasters/answer/7576553  
- Practitioner walkthrough: https://www.surch.com.sg/blog/google-search-console-long-tail-queries/  
- Related practitioner analysis and caveats: https://nclaursen.dk/blog/search-console-queries-aeo-strategy-backlog/

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: medium

---

## GSC-002 — Find question-shaped queries (not just long queries)

**Type:** First-party data mining  
**Cost:** Free  
**Use when:** The client wants to find informational questions that already surface in Google.

Try a language-specific starter pattern. English example:

```regex
^(how|what|why|when|where|who|which|can|could|does|do|is|are|should|will|would)(\s|$)
```

For Portuguese, adapt the starters, for example:

```regex
^(como|qual|quais|quanto|quantos|quando|onde|por que|porque|o que|quem|pode|vale a pena)(\s|$)
```

Review matches manually. The Portuguese expression is only a starting point: multiword starters and natural variations mean it will not capture every question. Combine with GSC-001 and inspect actual queries rather than assuming regex output is complete.

**Caveat:** Search Console uses RE2-compatible regular expressions. Avoid unsupported constructs and test the pattern in the interface. Regex matches query text; it does not classify intent reliably.

**Sources:**  
- Google Search Console regex filters: https://support.google.com/webmasters/answer/7576553  
- Practitioner pattern reference: https://github.com/AntifragileTech/antifragile-seo/blob/main/09-tools-and-automation/gsc-regex-filters.md

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: medium

---

## GSC-003 — Separate branded and non-branded demand

**Type:** First-party data analysis  
**Cost:** Free  
**Use when:** Brand searches distort the picture of non-brand discovery.

1. Build a case-insensitive regex containing the brand, domain, product names, and common misspellings.
2. Use **Matches regex** for branded demand and **Doesn't match regex** for a non-brand view.
3. Compare clicks, impressions, CTR, and average position over the same date range and dimensions.
4. Keep ambiguous terms and product names under manual review.

Example placeholder:

```regex
(examplebrand|example brand|example\.com|example product)
```

**Caveat:** Brand classification is business-specific. Do not assume every query containing a common word is branded.

**Source:** https://support.google.com/webmasters/answer/7576553

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: high

---

## GSC-004 — Find striking-distance queries and pages

**Type:** Practitioner method / prioritization  
**Cost:** Free  
**Use when:** The site has pages ranking near the first page or lower positions with relevant impressions.

1. In Search Console Performance, choose a completed 28–90 day window.
2. Review query/page combinations with average position roughly 8–20.
3. Prioritize only relevant terms with meaningful impressions and a page that satisfies the intent.
4. Inspect SERP composition and competing pages before changing title, content, internal links, or page structure.
5. Change one meaningful set of elements and record the baseline.

**Caveats:** Average position is an aggregate, not a fixed rank for every searcher. Position 8–20 is a triage range, not a Google ranking threshold or guaranteed opportunity. Segment by country, device, and search appearance where useful.

**Sources:**  
- Search Console performance report: https://support.google.com/webmasters/answer/7576553  
- Corey Haines marketing skills / SEO operating loops: https://github.com/coreyhaines31/marketingskills

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: medium

---

## GSC-005 — Find pages with high impressions and weak CTR

**Type:** First-party data analysis  
**Cost:** Free  
**Use when:** Search snippets may not communicate the page's actual value or intent.

1. Compare pages with similar query intent, country, device, and position bands.
2. Identify pages whose CTR is notably lower than comparable pages—not merely below an arbitrary universal benchmark.
3. Inspect the actual SERP: ads, AI features, local packs, featured snippets, brand strength, and competing titles.
4. Improve title and visible page promise only when it better represents the content.
5. Monitor clicks and conversions, not CTR alone.

**Caveat:** There is no universal ideal CTR by position that applies to every query and SERP.

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: medium

---

## GEO-001 — Build an answer-engine citation baseline

**Type:** Hypothesis-driven measurement  
**Cost:** Can be manual and free; automated monitoring may be paid  
**Use when:** A client wants to understand brand presence in AI-generated answers.

1. Define a fixed set of real customer questions, markets, languages, and relevant competitors.
2. Record the exact platform, date, prompt, account/region context when known, response, cited URLs, brand mentions, and factual accuracy.
3. Repeat the same question set periodically; do not compare different prompts as if they were a controlled experiment.
4. Track mention rate, citation rate, citation URL, factual accuracy, and referral/conversion outcomes separately.
5. Improve source pages with verifiable facts, clear authorship, original evidence, and accurate entity details where a real gap exists.

**Caveats:** AI answers are variable and personalized; a small prompt sample is not a universal ranking measurement. A mention or citation does not prove traffic or sales impact. Do not claim a guaranteed GEO ranking factor.

**Sources:**  
- GEO research paper: https://arxiv.org/abs/2311.09735  
- Practical agency measurement guidance: https://www.superlines.io/articles/geo-for-agencies

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: medium for the measurement method, low for any ranking effect

---

## TECH-001 — Validate crawl/indexability before writing more content

**Type:** Technical SEO diagnostic  
**Cost:** Free with a crawler such as SiteOne Crawler or command-line tools  
**Use when:** Important URLs are not indexed, organic traffic falls, or a site migration/release occurred.

1. Crawl the site and collect status codes, canonical, robots directives, indexability, internal inlinks, title, and sitemap membership.
2. Compare the crawl with Search Console Page indexing and URL Inspection evidence.
3. Separate discovered-but-not-indexed, crawled-but-not-indexed, blocked, duplicate/canonicalized, and server-error cases.
4. Fix the root cause on a small sample and verify the response before broad changes.
5. Do not use indexing APIs or repeated submission as a substitute for fixing crawlability and content quality.

**Caveat:** A crawler's "indexable" result is not proof that Google indexed the URL.

**Sources:**  
- Google crawl budget guidance: https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget  
- Google Indexing API eligibility: https://developers.google.com/search/apis/indexing-api/v3/using-api

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: high

---

## CONTENT-001 — Refresh a page only when evidence identifies a real gap

**Type:** Evidence-led content maintenance  
**Cost:** Free  
**Use when:** A page has declining clicks/impressions, changed facts, outdated examples, or a clear intent mismatch.

1. Compare equivalent periods (seasonality-aware where possible).
2. Check query mix, page intent, SERP changes, internal links, and competing pages.
3. Verify every factual claim and update only what is stale or incomplete.
4. Preserve useful sections and URLs; avoid changing dates without substantive updates.
5. Measure the changed page against a comparable baseline or control group when feasible.

**Caveat:** A traffic decline alone does not prove content decay. Check algorithm changes, demand, seasonality, tracking, technical incidents, and SERP changes.

**Provenance:** Added 2027-01-01 · Last verified 2027-01-01 · Confidence: medium

---

## Retired / prohibited shortcuts

- Rotating service accounts to bypass Google Indexing API quotas.
- Submitting ordinary pages through the Google Indexing API (eligibility is limited).
- Buying links or automating manipulative link schemes.
- Generating large volumes of near-duplicate doorway pages.
- Treating long GSC queries as confirmed AI prompts.
- Treating a 200 API response as proof of indexing.
- Claiming that `llms.txt` is a Google ranking requirement.

Official policy references:
- Spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Indexing API: https://developers.google.com/search/apis/indexing-api/v3/using-api
- Crawl budget: https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget
