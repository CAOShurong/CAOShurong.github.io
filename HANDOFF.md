---
schema_version: portable-project-memory/v1
handoff_revision: 28
updated_at: "2026-12-03T16:38:12+08:00"
updated_by: Codex
base_revision: git:ed98dd8d171998461b8b8b739b6eccad5ece0fee
workspace_fingerprint: sha256:639e6cba118ecac9aa373b88141e7ca7807a1c69c382a5413bb67c6efe8d79c3
context_fingerprint: sha256:a06a45b750361db01b500acc36cca00599955031258e27059e9bdb971d5afc28
status: complete
---
# Project Handoff

## Current objective
Give both languages a composed academic homepage, a well-framed portrait, and figures that explain the actual upstream contributions.

## Confirmed state
GitHub Pages published edition 4.3 from ed98dd8d171998461b8b8b739b6eccad5ece0fee in run 47067424978. The EN and ZH homepages have a separate bilingual profile and a three-figure section at #covers. Six homepage selections, ten cases, release acknowledgements and the dated public contribution snapshot remain available.

## Changed artifacts
The homepage layout is in build.py, credits.py and contributions.css. The 13 scientific images come from scripts/render_contribution_figures.py. Inputs and original PR links are documented in ASSET_SOURCES.md. The site's portrait is the original supplied file. The generated site runs without plotting libraries.

## Verification evidence
PASS — Full agent. The static build and both static checks passed. Edge and WebKit exercised the live site. Name ranges, portrait position, overflow, gallery links, figure dialogs, supplemental diagrams and language fragments were tested. Desktop and phone screenshots were inspected. QA.md records viewport scope.

## Decisions referenced
D-20261203-162800-profile, D-20261203-003000-gallery.

## Risks and unknowns
Device tests used emulated browser viewports. Benchmark magnitudes are specific to the conditions named in the source PRs. The previous alternate Sites deployment was outside this update.

## Next actions
Use the canonical GitHub Pages homepage to review the layout and illustrations.

## User decisions required
None.
