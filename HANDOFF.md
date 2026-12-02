---
schema_version: portable-project-memory/v1
handoff_revision: 24
updated_at: "2026-12-02T21:24:21+08:00"
updated_by: Codex
base_revision: git:4d45abad34794f0ce277963a29e2848dae0706ec
workspace_fingerprint: sha256:ac9389ac8ad76b93f95c2a3ec1be40ba3f04993810a902567a604d765312a2d3
context_fingerprint: sha256:6fe8d460c8ed3d326dbfa59ef550a92ddb36bf19b35a07827ff034cb389a21e3
status: complete
---
# Project Handoff

## Current objective
Polished bilingual academic homepage and curated upstream contributions with official attribution, December 2026.

## Confirmed state
GitHub Pages build and deploy succeeded for 4d45abad34794f0ce277963a29e2848dae0706ec, run 46890852201. At https://caoshurong.github.io/ the edition marker, both language routes, figure dialog, citations and mobile menu passed headless browser acceptance.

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
