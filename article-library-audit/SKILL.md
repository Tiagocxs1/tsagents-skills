---
name: article-library-audit
description: Audit a project's blog library for topic cannibalization, orphan pages, internal-link gaps, stale sources, material content decay and article coverage. Free/read-only by default; uses GitHub Markdown and connected Search Console data when available.
---

# Article Library Audit — TS Digitais

## Purpose and boundaries

Audit the existing article portfolio, not just one post. Default to read-only local analysis of the authorized article directory and public URLs. For panel-managed articles, the canonical source is the project's GitHub Markdown under its configured `content/blog/` path.

Do not scan the entire repository by default. Exclude hidden, generated, vendor, build, dependency, secret, private-note and report directories. Do not expose unpublished article content in public reports.

## Audit modules

### 1. Inventory and structural health

- List article path, title, slug, language, category, tags, author, publication/update dates and canonical URL when present.
- Detect missing/duplicate slugs, titles, canonical conflicts, malformed frontmatter and broken internal references.
- Build a directed internal-link graph and identify orphan pages (no inbound internal links), dead ends and useful reciprocal-link opportunities.
- Do not infer that a page is orphaned if the link inventory or sitemap is incomplete.

### 2. Topic overlap and cannibalization

- Extract topic/entity and intended reader task from title, H1, description, headings and body.
- Compare exact/near-duplicate topics and search intent, not just shared words.
- Use GSC query-to-page data and current SERP overlap when available; record confidence and evidence.
- Local text similarity alone is a candidate signal, not proof of cannibalization.
- Recommend one of: NO ACTION, DIFFERENTIATE, MERGE REVIEW, CANONICAL REVIEW or NOINDEX REVIEW. Explain the reader intent and URL value behind the recommendation.
- Never merge content, alter canonicals, noindex, delete pages or create redirects automatically.

### 3. Content freshness and decay

- Inspect material volatility: law/policy, product features, pricing, software versions, statistics, official guidance, screenshots and external sources.
- Compare Search Console periods only when property, URL normalization, date range, search type, country, device and filters are comparable.
- Review clicks, impressions, CTR, average position, query mix and URL-level changes separately. Consider seasonality, Google updates, migrations, tracking changes and small baselines.
- A 20% traffic decline may be used as a screening alert only; it is not proof of decay. A stale date alone is not proof of a problem.
- Prioritize materially wrong or harmful information first, then confirmed source/product/intent changes, then performance changes that survive investigation.
- Change `dateModified` only after substantive content changes.

### 4. Taxonomy and cluster health

- Review category/tag consistency in Markdown frontmatter.
- Identify duplicate labels, inconsistent naming and categories that do not help navigation.
- Treat archive thresholds and tag counts as heuristics, not Google rules.
- Do not sync terms to a live CMS from this skill; the panel's GitHub Markdown remains the source of truth.

## Evidence and output

Return:

1. Scope: repository, branch, article path pattern, public URL sample, date and limitations.
2. Inventory counts and parsing errors.
3. Topic clusters with each page's distinct intent.
4. Cannibalization candidates with evidence/confidence and recommended action.
5. Orphan/dead-end/link issues with exact source and destination.
6. Freshness queue with material-change reason, GSC evidence (if available) and suggested action.
7. Taxonomy observations.
8. Prioritized P0–P3 issues and next steps.

Use statuses PASS, PARTIAL, FAIL, NOT_VERIFIED and N/A. Keep GSC/GA4 metrics in their original units. Do not create an overall portfolio score or mix external provider scores.

## Permissions and safety

This skill is read-only. It must not:
- delete or overwrite article files;
- rename or move content;
- create redirects, canonical changes, noindex rules or sitemap changes;
- edit tags/categories in a live CMS;
- publish or deploy;
- invoke paid keyword/SERP APIs without separate explicit approval.

Any remediation that changes live URLs, visibility or content requires a separate user instruction and a diff/review first.

## Related skills

- `article-content-strategy/SKILL.md` for content planning and cluster architecture.
- `article-research-synthesis/SKILL.md` for source checks and competitive research.
- `technical-seo-audit/SKILL.md` and `siteone-crawler/SKILL.md` for technical crawl evidence.
- `google-analytics-implementation/SKILL.md` and connected GSC/GA4 sources for performance data.
