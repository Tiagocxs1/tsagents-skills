# Article Review Contract — TS Digitais

## Why this contract exists

The review must improve on the existing editorial checklist without replacing it, and must not collapse unlike measurements into a single score. This contract is adapted conceptually from the independent-review, severity and evidence-provenance patterns in AgriciDaniel/claude-blog. It is an original TS Digitais rubric.

## Separate scorecards

### 1. Editorial quality (0–100)

| Dimension | Weight | What is evaluated |
|---|---:|---|
| Reader-task coverage | 25 | Answers the actual search/reader intent with relevant depth and no padding |
| Factual integrity and evidence | 25 | Material claims are supported, contextualized and not overstated |
| Original value and usefulness | 15 | Real examples, useful synthesis, methodology or authorized first-hand evidence |
| Clarity and readability | 15 | Natural language, coherent progression and audience-appropriate terminology |
| Structure and navigation | 10 | Clear title/lead, logical headings and useful scanability |
| Voice and editorial consistency | 10 | Matches the approved author/brand voice without generic filler |

This score describes the article as writing. It is not a search ranking prediction or an authorship detector.

### 2. On-page SEO (0–100)

Use the existing SEO audit method and report its own score/checklist. Evaluate title, description, URL/slug, heading hierarchy, canonical, internal links, external references, image metadata, indexability and structured data where applicable. Do not infer technical pass from Markdown alone.

### 3. GEO / AI citation readiness (0–100)

Use the existing GEO/AI-readiness method and preserve its limitations. Evaluate entity clarity, self-contained explanations, claim provenance, rendered/indexable content and schema consistency where evidence exists. This is a heuristic, not a probability of being cited.

### 4. Technical validation

Do not fabricate a score from editorial inspection. Use Lighthouse, SiteOne, browser rendering, schema validation, link checks or the project's own test runners. Report the tool, URL, date, environment, commit and raw result. Keep each provider's scale independent.

### 5. Search/traffic performance

Search Console and GA4 values are observations, not article-quality score inputs: clicks, impressions, CTR, average position, sessions, engagement and conversions retain their original definitions, date ranges and dimensions.

## Severity

| Severity | Meaning | Action |
|---|---|---|
| P0 | Unsafe, materially misleading, fabricated, plagiarized, unauthorized or structurally broken content | Block approval/publication until corrected |
| P1 | Material weakness likely to undermine reader trust, task completion or compliance | Must be fixed or explicitly accepted by an authorized editor |
| P2 | Meaningful improvement with no immediate safety/truth blocker | Recommend and prioritize |
| P3 | Cosmetic or optional refinement | Advisory |

A score cannot cancel a P0. A high score never overrides a critical factual, legal, safety, privacy or permission failure.

## Evidence statuses

- VERIFIED: the source was fetched in this review run and directly supports the claim in matching context.
- PARAPHRASE: the fetched source supports the meaning, but wording/value differs slightly; explain the difference.
- WEAK: source is reachable but the specific claim is not clearly visible or its context is incomplete.
- NOT FOUND: fetched source does not contain the claimed evidence.
- REJECTED SOURCE: source is unsuitable or contradicts the claim.
- UNVERIFIED: no URL, inaccessible/paywalled/dynamic/image-only source, or fetch not performed.

Do not convert UNVERIFIED to VERIFIED using memory or search snippets.

## AI-style diagnostics

Use two levels of diagnostics:
1. Lexical: repetitive stock phrases, empty transitions, hype, vague claims and generic openings.
2. Structural/rhythmic: repeated question-shaped headings, overly symmetrical lists, monotonous sentence cadence, repeated paragraph shapes, excessive throat-clearing and formulaic conclusions.

These are editorial signals only. They do not prove AI authorship, must be contextualized, and must not independently reduce the score or block publication. Preserve deliberate stylistic choices that fit the brand and reader.

## Reviewer output format

```yaml
article_path: content/blog/example.md
source_sha: <exact GitHub blob SHA>
reviewed_at: <ISO-8601>
editorial_quality:
  score: 0
  dimensions: {}
on_page_seo:
  score: null
  status: NOT_VERIFIED
geo_readiness:
  score: null
  status: NOT_VERIFIED
technical:
  status: NOT_VERIFIED
  evidence: []
fact_check:
  verified: 0
  paraphrase: 0
  weak: 0
  not_found: 0
  rejected: 0
  unverified: 0
findings:
  - severity: P0
    location: <heading/line>
    issue: <specific finding>
    evidence: <support>
    fix: <concrete action>
gates:
  - name: <gate>
    status: NOT_VERIFIED
    evidence: <run/reference or reason>
review_freshness: CURRENT
```

The reviewer must return actual values, not leave placeholders. If the source SHA is missing, the review is not bound to a revision and cannot be considered current.

## Applicability and fairness

- Apply the canonical TS Digitais article checklist's Essential / Recommended / Optional-Experimental labels.
- Mark non-applicable items N/A with a reason; do not penalize an article for not having optional audio, video, comments, PDF, FAQ, a fixed word count, a fixed number of images or a specific layout.
- YMYL, legal, medical, financial and safety topics require an appropriately qualified human review where applicable. An AI review is not a professional sign-off.
- Never invent author credentials, reviewers, experience, tests, testimonials, certifications, original research or performance outcomes.
