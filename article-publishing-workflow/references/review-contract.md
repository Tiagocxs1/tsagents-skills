# Article Review Contract — TS Digitais

## Why this contract exists

The review must improve on the existing editorial checklist without replacing it, and must not collapse unlike measurements into a single score. This contract is adapted conceptually from the independent-review, severity and evidence-provenance patterns in AgriciDaniel/claude-blog. It is an original TS Digitais rubric.

## Existing panel score and independent review

The panel already has a checklist-based 0–100 article audit in `SiteContentLibraryScreen` / `evaluateGitHubArticleAudit`. It evaluates rendered Markdown preview plus frontmatter, manual confirmations, structure/readability, SEO metadata, on-page checks, context/conversion, image/alt, search intent/semantic coverage, authorship/trust, and public HTML/schema checks. The same score is surfaced in the article library and editor modal.

**Preserve this existing score as the panel's Article Content + On-page Readiness score. Do not create a second 100-point reviewer score or replace the current checklist with Claude Blog's five-category score.** The current score is a checklist-based heuristic; it is not proof that claims are true, that sources are authoritative, that the page passes a live technical audit, or that Google/AI systems will rank or cite it.

The independent `quality-reviewer` subagent already exists in the panel's TS Deep Agent runtime. Reuse it for a qualitative second-pass review. It must return:
- review disposition: PASS, NEEDS_WORK or BLOCKED;
- P0/P1/P2/P3 findings with exact article locations and concrete fixes;
- factual-claim/source verification gaps;
- brand/voice and reader-task observations;
- limitations and tests not executed;
- exact GitHub source SHA reviewed.

The independent reviewer does **not** emit another overall numeric score. It checks the article beyond what the checklist-based panel checklist can establish.

### Keep external measurements separate

- GEO / AI Readiness: use the existing GEO skill and preserve each provider's original score/scale and date.
- Technical SEO / Core Web Vitals: use Lighthouse, SiteOne, PSI/CrUX and actual rendered page evidence; do not mix into the panel's article score.
- Search Console / GA4: clicks, impressions, CTR, queries, position, sessions and conversions remain performance observations, never quality-score inputs.
- Fact-check: claim-level evidence statuses are not converted into an arbitrary composite score.

No score may cancel a P0. A high checklist-based score never overrides a critical factual, legal, safety, privacy or permission failure.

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

The independent modal reviewer returns strict JSON and never creates another numeric score:

```json
{
  "status": "PASS | NEEDS_WORK | BLOCKED | NOT_VERIFIED",
  "summary": "Concise qualitative disposition and rationale.",
  "findings": [
    {
      "severity": "P0 | P1 | P2 | P3",
      "location": "Heading, paragraph or exact section",
      "issue": "Specific defect or improvement",
      "evidence": "Relevant article passage or verified evidence gap",
      "recommendation": "Concrete correction"
    }
  ],
  "claims": [
    {
      "claim": "Material factual claim",
      "verdict": "VERIFIED | PARAPHRASE | WEAK | NOT_FOUND | REJECTED_SOURCE | UNVERIFIED",
      "evidence": "Source and context, or the missing evidence"
    }
  ],
  "limitations": ["Checks not performed or evidence unavailable."],
  "article_sha": "Exact GitHub blob SHA reviewed"
}
```

The backend adds the canonical review timestamp, reviewer identity, model, status and SHA to the persisted report. The report is saved only if the existing Quality Reviewer subagent was actually delegated, the response is valid JSON, and the GitHub SHA still matches at save time. Fallback responses, stale SHA responses and unconfirmed reviewer delegation are not persisted.

The modal's existing checklist-based 0–100 Article Content + On-page Readiness score remains the only article checklist score. This independent report does not emit editorial-quality, SEO, GEO or technical numeric totals. GEO/provider scores, technical measurements and GSC/GA4 observations remain separate.

## Applicability and fairness

- Apply the canonical TS Digitais article checklist's Essential / Recommended / Optional-Experimental labels.
- Mark non-applicable items N/A with a reason; do not penalize an article for not having optional audio, video, comments, PDF, FAQ, a fixed word count, a fixed number of images or a specific layout.
- YMYL, legal, medical, financial and safety topics require an appropriately qualified human review where applicable. An AI review is not a professional sign-off.
- Never invent author credentials, reviewers, experience, tests, testimonials, certifications, original research or performance outcomes.
