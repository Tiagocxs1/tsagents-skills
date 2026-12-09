# Article Quality Gates — TS Digitais

This is a platform-adapted gate contract, not a requirement to generate the same artifacts for every CMS. Markdown is canonical when the project uses the existing GitHub article library. HTML, PDF, screenshots and media are required only when the target platform/workflow actually needs them.

| Gate | Scope | PASS evidence | Blocking conditions |
|---|---|---|---|
| 1. Context and capability | Project, platform, brand, source repo, permissions, required tools | Correct project/repo/path/branch identified; relevant skills and review capability available | Wrong project, missing authority, unavailable mandatory reviewer, unclear source of truth |
| 2. Source and format integrity | Markdown/frontmatter, placeholders, required fields, revision | Valid source, expected frontmatter, no unresolved draft markers, exact GitHub SHA captured | Corrupt/incomplete Markdown, unsafe frontmatter, unresolved mandatory placeholders, SHA mismatch |
| 3. Evidence and editorial quality | Research, citations, factual claims, structure, voice, content | Fact-check evidence; independent Quality Reviewer report bound to exact SHA; P0 cleared; Essential requirements addressed | Fabricated/unsupported load-bearing claim, plagiarism, unsafe instructions, material misrepresentation |
| 4. Rendered experience and technical checks | Actual rendered page, responsive layout, accessibility, schema, performance | Browser/render evidence plus applicable automated reports, tied to URL/environment/commit | Broken primary content, unusable mobile layout, invalid required schema, critical accessibility/security issue |
| 5. Asset, link and publication integrity | Images, alt text, external/internal links, canonical, deployment | Assets resolve; links checked; alt text meaningful; publication run and public URL verified when publishing | Broken critical asset/link, unauthorized asset, wrong canonical, failed deployment or unverified production state |

## Gate statuses

- PASS: the check ran and all applicable requirements passed.
- PARTIAL: it ran, but non-critical gaps remain.
- FAIL: a blocking defect was observed.
- NOT_VERIFIED: the check did not run or evidence was unavailable.
- N/A: genuinely not applicable, with a reason.

NOT_VERIFIED is never PASS. N/A cannot be used to bypass an independent render, link or asset check when that check is applicable.

## Repair loop and revision freshness

1. Capture the current source SHA before review.
2. Run the panel's existing checklist-based Article Content + On-page Readiness checklist and the independent `quality-reviewer` qualitative review. Preserve their distinct purposes; do not create a second 100-point score. Run the other gates in order and record evidence.
3. Fix the source or implementation when a gate fails.
4. Any source edit invalidates the prior reviewer report and any report bound to the previous SHA.
5. Re-run the affected checks, then the independent review against the new SHA.
6. Use a bounded repair loop (maximum three full repair cycles by default). If still blocked, return the diagnostic and ask for an authorized decision; do not present the article as approved.

The panel's GitHub API returns the Markdown file SHA on read/save. Bind the review to that SHA. A later save that returns a different SHA marks the previous review stale.

## Rendering policy

- Do not require a PDF, hero image, audio file or screenshot unless the target publishing platform or user request requires it.
- For Astro/SSG projects, verify the generated public HTML and the canonical URL.
- For WordPress, verify the saved draft/post and its rendered public or preview page according to the project's permissions.
- For all platforms, verify the exact output that will be published, not only the Markdown source.
- Preserve screenshots/reports as evidence when the relevant tool supports them, but do not commit temporary reports to a production deployment branch.


## Existing panel checklist

The current panel article modal already computes a 0–100 score from its checklist-based rendered-Markdown/frontmatter checklist and shows the checklist items with manual confirmations. Preserve it as the Article Content + On-page Readiness score. It is not the independent review and does not verify sources, live technical conditions, GEO, or search performance. The independent `quality-reviewer` subagent returns P0–P3 findings and PASS/NEEDS_WORK/BLOCKED without a duplicate numeric score.

The score's manual confirmations must be based on actual inspection. Do not mark first-hand experience, claim/source validation, author/reviewer credentials, SERP intent, semantic coverage, or public HTML/schema as passed merely because a checkbox exists. The reviewer should flag any confirmation that lacks evidence.
