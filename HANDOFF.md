---
schema_version: portable-project-memory/v1
handoff_revision: 25
updated_at: "2026-12-02T21:26:01+08:00"
updated_by: Codex
base_revision: git:68968adb2798bc859db5c6eb02549a7faee22b0e
workspace_fingerprint: sha256:9e807b59ee61316fab718031be565b6d6aded1bb0563730c308dc5f606fd483f
context_fingerprint: sha256:71e38955bb877d81fd99afb53da878d96b5dd76f1b7e7bd5e3f3c377590ba560
status: complete
---
# Project Handoff

## Current objective
Polished bilingual academic homepage and curated upstream contributions with official attribution, December 2026.

## Confirmed state
GitHub Pages build and deploy succeeded for 4d45abad34794f0ce277963a29e2848dae0706ec, run 46890852201. At https://caoshurong.github.io/ the edition marker, both language routes, figure dialog, citations and mobile menu passed headless browser acceptance. The canonical local checkout was fast-forwarded and its rebuilt 24 routes passed both public-output checks.

The alternate public Sites host remains on version 6. The new payload passed local canonical checks. Automatic approval review rejected the additional public mirror publication, citing scope and the previous source baseline. No mirror update was published.

## Changed artifacts
build.py, style.css, contributions.css, upstream.py, credits.py, seo.py, three original WebP schematics and refreshed Chinese webfonts. Pages serves the generated site/ directory. The public mirror preserves the primary canonical URLs.

## Verification evidence
PASS — Full agent. Both static validation scripts passed, including contact privacy, language routes and search metadata. Desktop and mobile browser checks covered image loading, overflow, navigation, language switching, publication figures and citations. QA.md records the viewport matrix and source scope.

## Decisions referenced
D-20261202-210000-upstream. Preserve established privacy, bilingual and research-first decisions. Previous releases remain in Git history.

## Risks and unknowns
The PR count is a dated public snapshot. The diagrams illustrate the technical concepts. The archived September CV is dated separately. In-person phone hardware and owner aesthetic review were outside the verification matrix.

## Next actions
Refresh the contribution snapshot when the next edition is requested.

## User decisions required
None.
