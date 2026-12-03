---
schema_version: portable-project-memory/v1
project_name: CAO Shurong academic website
updated_at: "2026-12-03T00:38:53+08:00"
---
# Project Context
## Objective
Complete bilingual academic website at https://caoshurong.github.io, authorized by user on 2026-09-11 (Just do it, 开始吧). High-quality, real browser verification required before completion. User reviews in morning; do not artificially delay or claim unverified completion.
## Deliverables
English default, full Chinese equivalent, corresponding route switching with explicit language routes. Home, research, publications, project details, education/experience, public CV and contact. Actual paper figures and selected project visuals. Latest user supplied gray-jacket portrait; official NJU/CUHK crests and HKUST (Guangzhou)/Cambridge exchange logos, without exchange dates; no generic vertical-integration hero. Three simultaneously illustrated research directions, large publication figures, full-width engineering project grid, education/exchange side rail and explicit dropdown navigation. NJU undergraduate to CUHK PhD progression. Maintainer and upstream contributor identity. Public-safe downloadable CV. Real local and live browser acceptance. Portable project handoff.
## Scope and non-goals
Version 3 is a compact identity-first academic redesign informed by actual researcher websites: real portrait, PhD identity, research summary and contact actions within the first viewport; light purple palette, Newsreader English headings and Noto Sans SC Chinese typography, scientific figures, publications beside an academic side rail, and modest purposeful motion. Versions 1, 2 and 3 are retained as tags v1.0.0/v2.0.0/v3.0.0 and branches archive/v1.0/archive/v2.0/archive/v3.0. V3.1 refines this composition with a large GitHub Profile feature and actual contribution screenshots, improved Chinese typography and drawn SC initials. No invented reference portraits/papers/dates. No unrelated visual gimmicks, irrelevant badges, empty controls or fake metrics. No paid service. Original documents untouched. V3.2 explicitly authorizes the profile repo CAOShurong/CAOShurong (homepage banner and account website field) and the separate academic-website-mirror Sites checkout for a free public alternate URL. Other repositories remain outside scope.
## Project map
build.py/content.py generate site/. assets/ holds selected public images/PDF. scripts/ validation. Root Markdown holds project handoff. Raw personal source documents stay outside repository.
## Latest accepted scope
On 2026-09-13 the owner accepted the current V3.3 website as final. Preserve its appearance and all prior rollback references, except the owner-requested simplification of header navigation to direct links without dropdown menus. Earlier palette/subpage exploration is archival and is not an active redesign request. Current deliverables are an independent D-drive backup and search discoverability improvements, with GitHub.io as the canonical primary and Sites as the free alternate. The owner explicitly authorized backup outside Codex, overriding the normal E-drive workspace location for that deliverable. Search indexing/ranking must be distinguished from submitted requests.
## Commands and verification
Build: Python build.py. Preview: python -m http.server 8765 --bind 127.0.0.1 --directory site. Deploy site/ via GitHub Actions Pages. Use real browser checks desktop/mobile, language, links, details, CV, reload and published site. Privacy scan all public source and PDFs. After public Chinese text changes: build, run scripts/refresh_chinese_font.py, rebuild and inspect.
## Constraints
Payloads on E:. Public contact only shurongcao0819@gmail.com. Institutional email displayed literally **********@link.cuhk.edu.hk; full local part must never be in source, links, metadata, PDF or git history. Contact note requests Gmail first for subsequent communication through the university email. No phone. New public CV replaces old inaccurate/private version. Source truth is latest user corrections over old CV.
## Data and provenance
CUHK EE PhD year one, Prof. Ni Zhao, exploring BEOL/M3D/low-temperature/p-type oxide/complementary devices, not a fixed dissertation nor demonstrated ALD/CVD proficiency. NJU B.Eng. Integrated Circuit and System Design 2022–2026. FALCO-WAFER co-first author, IEEE ITC-Asia2025 pp43–47, DOI 10.1109/ITC-Asia67627.2025.00016; 90.7% AP@0.5,7.19% FNR,13.3M parameters,5723 images. Texture-AD arXiv2409.06367 fourth author; CVM2026 is same work. Latest presentation choice: keep publication author order and original stars, but omit explicit author-position labels and equal-contribution notes. Local September2026 CV and January2026 PPT contain useful detail but some stale authorship and metrics. Guo Xie Birong Scholarship (郭谢碧蓉奖学金), Nanjing University, RMB 10,000 confirmed by owner; no personal award year inferred. Prioritize over People’s Scholarship. Avoid uncertain GPA/rank. One granted vacuum-gauge patent is verified in D-20260911-030000-patent.
## Runtime and capability dependencies
Python stdlib build, bundled reportlab for CV, plain HTML/CSS/JS, authenticated gh CLI. No global installs. Static local assets no analytics.
## Definition of done
Complete EN/ZH pages and relevant detail routes, actual desktop/mobile visual review, functional navigation and explicit language routing, paper/project/CV/contact links, refresh/reopen, actual published URL validation, privacy audit and valid handoff fingerprints. Blocked checks explicitly recorded.
## Glossary
BEOL = back-end-of-line; M3D = monolithic 3D. Upstream contributor is not automatically upstream maintainer. Confident academic writing; no repetitive evidence disclaimers on site.

## Official project recognition
Owner authorized a dedicated section and bilingual page for the strongest official contributor acknowledgements. Preserve the accepted site composition and direct navigation. Showcase GitHub MCP Server, CycloneDX, rclone and tox, with source links and concise technical contribution summaries; no implied employment, endorsement or maintainership. Keep GitHub Profile English-only and display ShurongCAO there; website Chinese identity remains for Chinese search.

## Current refinement (supersedes frozen V3.3 appearance)
The owner authorized redesign informed by web design references on 13 September. Follow DESIGN_NOTES.md. Use purple for identity and active elements, neutral content backgrounds, differentiated page layouts, Song-style Chinese headings and readable sans body. Merge home open-source sections, link eight official upstream records, remove CV navigation and home entry points, keep Contact, and place Contributions between Publications and Projects. Root always English, irrespective of earlier language selection. Old routes and rollback history remain. Green alternative was explicitly rejected.

## December 2026 academic edition

The December edition supersedes the earlier editorial layout. Research remains first, with the portrait, bilingual identity, paper figures and direct navigation. The dated public upstream snapshot and featured PRs are maintained in upstream.py. Named release credits and retained upstream project records are in credits.py. The existing public Sites deployment mirrors the primary GitHub Pages site.

## December 3 bilingual mobile visual gallery

The homepage shows six representative examples. The bilingual contribution page presents ten cases from upstream.py with stable fragment links and an upstream credits section. The original covers and diagrams use a consistent 5:3 frame. ASSET_SOURCES.md lists their source PRs and ARTIFACTS.md records file hashes. GitHub Pages serves the current edition.

## Academic homepage composition

The homepage introduces the researcher with the supplied portrait, the two names on independent lines, affiliation, contact links and a short research overview. The next section contains three PR-linked scientific figures with captions. On narrow phones each figure takes a full row. The other three homepage PR selections appear with the contributor records further down. The scientific figures, PR inputs and illustrative assumptions are documented in ASSET_SOURCES.md.
