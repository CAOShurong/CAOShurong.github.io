---
schema_version: portable-project-memory/v1
handoff_revision: 27
updated_at: "2026-12-03T16:01:33+08:00"
updated_by: Codex
base_revision: git:4b14b37823aefa60b061264ce0177fa1ab85a7fd
workspace_fingerprint: sha256:f470775b4f844cd9c2b51c8035d53bedb54355405de36628b9b44e74634ebc9e
context_fingerprint: sha256:81382d5ee70ad2d8a1c00aecfa9fafff6a6cf5d9131d3d814d38a3f37265bd6c
status: complete
---
# Project Handoff

## Current objective
Make the concept covers immediately visible on desktop and phone and allow readers to enlarge the artwork itself.

## Confirmed state
Edition 4.2 is live on the canonical GitHub Pages host. The gallery is at https://caoshurong.github.io/#covers and https://caoshurong.github.io/zh/#covers. Three labeled cover tiles sit in the first viewport in the tested layouts. Clicking the artwork opens the full cover. The case page contains a separate technical diagram link. The dated 162-PR snapshot and ten illustrated cases carry over from 4.1.

## Changed artifacts
build.py, credits.py, contributions.css and app.js implement and style the entry points and image viewer. The existing 13 WebP assets are identified in ASSET_SOURCES.md and ARTIFACTS.md.

## Verification evidence
PASS — Full agent. The Pages run 47062466084 published 4b14b37823aefa60b061264ce0177fa1ab85a7fd. Both static checks passed. QA.md records local and live browser checks including the three desktop sizes, first-viewport photo positions, full-size display, keyboard dismissal and gallery return links.

## Decisions referenced
D-20261203-180000-covers and D-20261203-003000-gallery.

## Risks and unknowns
Browsers with differing fonts and zoom can place the artwork at a different height. Verification used desktop browser viewports. The separate Sites host was last recorded at version 6.

## Next actions
Use the canonical homepage for reviewing this revision.

## User decisions required
None.
