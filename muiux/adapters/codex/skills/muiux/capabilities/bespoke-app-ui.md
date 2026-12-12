---
id: bespoke-app-ui
role: application-ui-engineering
resumable: true
when: —
after: []
outputs: ["app_ui_direction", "app_ui_surface"]
checks: ["system_and_task_facts_grounded", "data_and_states_authentic", "continuity_and_keyboard_operable", "wasm_audit_and_sync_verified", "project_design_owners_respected"]
check_conditions: {"wasm_audit_and_sync_verified": "Node.js 20+ is available for audit.mjs; Playwright rendered captures and check-design-sync.mjs run when a browser/Playwright is available, and are otherwise disclosed as unverified with static WASM audit results reported."}
intents: [{"id": "unparalleled.app-ui", "description": "Design, build, or overhaul production application interfaces people work in — data-dense tables, dashboards, charts/visualizations, editors, forms, settings, inboxes, admin views, and spatial tools — with real or labeled consistent data, selection/edit continuity, recovery states, keyboard operation, and WASM/Playwright verification. Starts also from the symptom: an app screen or dashboard that looks like a generic card-heavy template, loses context when selecting or editing rows, or hides dense comparisons.", "excludes": ["Full-stack feature implementation with backend persistence or API wiring when no UI design, layout, data-density, or craft overhaul is requested.", "Public marketing websites, landing pages, portfolios, and product-story sites belong to bespoke-website, visual-direction, scroll-storytelling, or reference-design.", "Standalone single-file clickable HTML mockups built before touching production code belong to ui-prototype; low-fidelity greyscale structural sketches belong to wireframe.", "End-to-end use-case extraction and Mermaid screen-map diagrams without building production UI belong to ux-flows.", "Report-only audits or identity-preserving micro-polish without redesigning task structure belong to deterministic-design-audit, design-review, interface-polish, or surface-polish."]}]
tools: [{"name": "file-access", "purpose": "Inspect codebase stack, tokens, and real data models, write .unparalleled/ working design records when needed, and implement production application UI components and styles.", "required": true}, {"name": "shell", "purpose": "Run packaged Node.js tools in <package_root>/scripts/unparalleled/.agents/skills/ (unparalleled/scripts/{intent,detect-design-system,ledger-check,brandkit,palette-library,audit}.mjs and unparalleled-ui/scripts/{capture,check-contract,check-contrast,check-design-sync,generate-tokens,inspect-motion,score-palette}.mjs). capture.mjs --install downloads Playwright/Chromium from npm into ~/.cache/unparalleled/playwright when missing and needed.", "required": false}, {"name": "image-inspection", "purpose": "Inspect desktop, tablet, phone, 320px, and reduced-motion screenshots captured by capture.mjs.", "required": false}, {"name": "subagents", "purpose": "Optional prompt-architect intake and independent quality-review pass when the host offers subagents; otherwise run inline and disclose.", "required": false}, {"name": "question-form", "purpose": "Ask consequential task, data-scope, or partial design-system questions once before building.", "required": false}]
hooks: []
conflicts: ["visual-direction", "scroll-storytelling"]
reads: ["design_file", "design_tokens", "component_inventory", "aesthetic_direction", "intent_read", "design_reasoning_kit", "ux_handoff", "screen_map", "wireframe_decision", "motion-spec", "reduced-motion"]
---
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->

# Bespoke Application UI (data-dense interfaces, tables, charts and workflows)

Designs, builds and overhauls working application surfaces (dashboards, sortable data tables, charts, editors, forms, settings, inboxes and spatial tools) around a real task and data model rather than themed card shells. `<UI>` below stands for `<package_root>/scripts/unparalleled/.agents/skills/unparalleled-ui` and `<UP>` for `<package_root>/scripts/unparalleled/.agents/skills/unparalleled`.

## Behavior

`<UI>/SKILL.source.md`, `<UI>/workflows/scaffold-app-screen.md`, `<UI>/references/*.md` and `<UI>/references/intelligence/*.md` are the full version of this method. Open only the reference file the current step needs; where this body and an original differ, the original wins, except for the changes listed under Sources. Keep working directory at the **project root**.

1. **Detect existing system and ground task truth** (`<UI>/SKILL.source.md` invariants `I1`–`I6`, `I9`, `I12`, `<UP>/references/existing-design-system.md`, `<UI>/references/product-md.md`).
   - For a local fix on an existing screen (`I9`), inherit existing tokens, `DESIGN.md` and task structure, skip directly to step 3, and verify only what changed.
   - Run `node "<UP>/scripts/detect-design-system.mjs" . --json` (and read any confirmed project `DESIGN.md`, `design_tokens`, or `aesthetic_direction`). An `established` system or confirmed project `DESIGN.md` makes the build **system-bound**: lock existing tokens, type scale, spacing, components and do-not-edit files, write any missing-token request to `.unparalleled/system-proposals.md` instead of forking tokens, and focus design craft on task hierarchy, density, state continuity and recovery.
   - Run `node "<UP>/scripts/intent.mjs" "<request>" --kind ui --json` (unless `intent_read` is already recorded). Identify who performs the task, what decision or edit the screen serves, real record shapes, error consequences and gaps. When key task facts are missing, ask once; otherwise record concise working notes (`.unparalleled/product.md` in guided milestones, or `.unparalleled/direction.md` in autonomous runs).
2. **Reason and design for the task** (`<UI>/references/{craft-foundation,premium-workflows,anti-slop-invariants,generic-tells}.md`, `<UI>/references/intelligence/README.md`).
   - Doubt the statistical-centre dashboard (KPI card row + sidebar + empty chart). Every surface signature must improve the recurring task: preserve comparison context across selection/filtering, expose edit consequences before commit, or clarify spatial/data relationships.
   - When **not** system-bound, walk the 9-step reasoning ledger (`<UP>/references/design-reasoning.md` + `ledger-check.mjs`), derive certified colour roles (via `palette-library.mjs` Wada adaptation + `check-contrast.mjs` or `color-intelligence` on `PATH`; never neon-on-slate or reflexive SaaS indigo), and choose guided review (`.unparalleled/design.md` + `.unparalleled/design.html` checked with `check-design-sync.mjs`, never overwriting root `DESIGN.md`) or the autonomous lean path when the user asked to build straight through.
   - Apply discipline references just in time:
     - **Tables & density** (`<UI>/references/data-density-tables.md`): real tabular comparisons only, `tabular-nums`, unit alignment, accessible `<caption>`/name, `<button>` inside sortable headers with live `aria-sort`, row actions discoverable without hover, selection distinct from focus, opaque contrast-tested sticky headers, named horizontal-scroll regions on narrow screens.
     - **Data visualization** (`<UI>/references/data-visualization.md`): start from the decision question; compute totals, counts, deltas and percentages from the same records (label demo data explicitly; distinguish `0`, missing, stale, partial and loading); truthful axes/domains; semantic colour + text/shape redundancy; direct labels or accessible summary/table fallback.
     - **Continuity & spatial tools** (`<UI>/references/interaction-choreography.md`): shared visual/spatial anchor from record → detail/editor; preserve filter, sort, scroll and focus across refresh/back/Escape; distinguish local reversible edits from destructive/remote writes (real pending/retry/undo, never premature celebratory states; respect recorded `motion-spec` / `reduced-motion`); keep semantic DOM task controls and recoverable fallbacks alongside canvas/WebGL surfaces (`<UI>/references/pipeline-3d.md`).
3. **Build progressive slices and states** (`<UI>/workflows/scaffold-app-screen.md`).
   - Implement the primary task and recovery path first, then initial loading, refresh-in-progress, empty data, zero-filter results, long/extreme values, partial failure and full error states, using shared tokens and plain task copy (`<UP>/references/copy-positioning.md`, `<UI>/references/human-writing.md`).
4. **Verify deterministically and visually** (`<UI>/references/{visual-review-loop,rendered-review,quality-review}.md`).
   - When a dev/preview URL or HTML entry can run in Playwright, capture desktop (1440), laptop, tablet, phone (390), 320px and `--reduced-motion` with `node "<UI>/scripts/capture.mjs" --url <url> --out .unparalleled/captures --round 1` (passing `--install` once after announcing source/cache destination if Playwright is missing), run `check-design-sync.mjs` when `.unparalleled/design.md` exists, inspect every opened capture across busy/sparse/long/error states and keyboard Tab/Enter/Escape paths, fix blockers/majors, and re-capture. Disclose any unrun check honestly as unverified. Record `app_ui_direction` and `app_ui_surface`.
   - Run `node "<package_root>/capabilities/tools/check-design.mjs" --css "<css-glob>" --html "<html-or-built>" --scripts "<js-tsx-glob>" [--capture <round-dir>] [--expect <brandkit.json>] --strict`.
   - With captures, pass `--capture <round-dir>` to `check-design.mjs`. For a primary action add `--url <same-url-or-file> --action "<unique CSS selector>"` to check visibility across the captured widths. Inspect 320 and 390 px, keyboard focus and reduced motion. Report the combined verdict, layout issues and original WASM counts separately. Missing measurements stay unverified. A WASM pass alone cannot clear a layout failure.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. Return both required output keys as JSON strings. For a mapped step, submit them through the coordinator's `step` or `record` command with the step's `map_id` and `capability`. Read earlier outputs from `recorded_outputs` or `<state_dir>/map.md` only. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `app_ui_direction` `{"task": "...", "system_mode": "system-bound|custom", "signature_mechanism": "...", "tokens_source": "..."}`, `app_ui_surface` `{"files_changed": ["..."], "states_implemented": [], "audit_verdict": "pass|fail|unverified", "captures": []}`.

## Specifics

- **Look and motion authority.** A confirmed project `DESIGN.md` (not starter/reference; minus `unresolved` and `proposed`) and any `established` codebase design system come first and are never rewritten here (`design-file` owns root `DESIGN.md`). Keep Unparalleled's own milestone artifacts (`product.md`, `design-reasoning.md`, `design.md`, `design-contract.json`, `captures/`) inside `.unparalleled/` (or a scratch folder) unless the user asks to commit them. A recorded `motion-spec` and `reduced-motion` govern transition timings where recorded.
- **Honest completion (`I8`).** Never claim rendered, keyboard or zoom verification from static audit scores alone; report unrun browser checks explicitly.

## Checks

- **system_and_task_facts_grounded**: `detect-design-system.mjs` (and any project `DESIGN.md`) was checked before choosing tokens, and layout/density decisions trace to concrete user tasks and data shapes rather than generic dashboard cards.
- **data_and_states_authentic**: totals, counts and deltas compute consistently from the displayed records (with demo data labeled), and loading, refresh, empty, no-results, stale and error recovery states are implemented.
- **continuity_and_keyboard_operable**: selection, filter, sort, focus and edit context persist across navigation/refresh, row actions work without hover, `aria-sort`/table semantics and labels hold, and `prefers-reduced-motion` keeps immediate feedback.
- **wasm_audit_and_sync_verified**: `audit.mjs` ran with blockers resolved (or justified against locked brand tokens), and Playwright multi-width/reduced-motion captures were opened and repaired when a browser was available.
- **project_design_owners_respected**: root `DESIGN.md`, `docs/brand-guidelines.md` and locked design-system files were not overwritten; system gaps were routed to `.unparalleled/system-proposals.md`.

## Sources

- AI intent mapping: `unparalleled-ui` (`.agents/skills/unparalleled-ui/SKILL.md`, `workflows/scaffold-app-screen.md`, `references/*.md`, `references/intelligence/*.md`, `scripts/*.mjs`, `templates/*`) → `unparalleled.app-ui`, paired with core engines in `.agents/skills/unparalleled/` (`scripts/{intent,detect-design-system,ledger-check,brandkit,palette-library,audit}.mjs` and `references/{existing-design-system,design-reasoning,copy-positioning,motion-engineering}.md`).
- Source: unparalleled (`Phantom-Con-Artist/unparalleled-skillset@48caf5d8`, commit `48caf5d8e6766fb1799e4c2dca9cd0c50a671840`, pin `static`, MIT, Copyright (c) 2026 Subhradeep Sarkar). Packaged under `<package_root>/scripts/unparalleled/.agents/skills/{unparalleled,unparalleled-ui}/`.
- Changes for coexistence (ADR-0017):
  - The WASM score can miss browser findings. Run the pinned WASM through capabilities/tools/check-design.mjs to retain its verdict and combine it with the capture and primary action checks.
  - Frontmatter activation and `I2 INTAKE_FIRST` mandatory subagent dispatch are adapted to coordinator routing and optional `subagents` tool (matching `guides/unparalleled.md` §3 fallback when delegation is unavailable or unnecessary).
  - Working records (`product.md`, `design.md`, `design-contract.json`, `captures/`) default to `.unparalleled/` so root `DESIGN.md` remains exclusively owned by `design-file` (owner decision of 2026-11-17), and confirmed `DESIGN.md` tokens trigger `system-bound` mode (`I12`).
  - Colour certification uses packaged Node Wada/contrast scripts or optional external `color-intelligence` on `PATH` (nested `packages/color-intelligence/LICENSE` excluded by ADR-0005 INV-001); Studio (`packages/studio-*`) is omitted.
  - Recorded `motion-spec` / `reduced-motion` take precedence on transition durations (package timing rule of 2026-11-12).
- Runtime dependencies: Node.js 20+ for offline WASM/intent/Wada/contract scripts; Playwright (`capture.mjs --install` or project Playwright + Chromium) for rendered multi-viewport captures and `check-design-sync.mjs`. No API keys. Hooks: none.
- Relations:
  - `ui-prototype` and `wireframe` (complementary upstream / beside by deliverable): `wireframe` explores greyscale lo-fi structure and `ui-prototype` builds single-file clickable HTML mockups, whereas `bespoke-app-ui` engineers production data-dense application screens and components in the codebase (reading `wireframe_decision`, `aesthetic_direction`, `ux_handoff`, `screen_map`).
  - `design-reasoning` (same source, upstream): `reads` `intent_read` and `design_reasoning_kit` when run as a separate preliminary step.
  - `ux-flows`, `ux-laws`, `design-tips` (complementary): `ux-flows` supplies `ux_handoff` and `screen_map`; `ux-laws` and `design-tips` review or refine task friction and 20 UI tips without `unparalleled-ui`'s data-table/chart pipelines and WASM audit.
  - `design-file` (authority upstream via `reads`): confirmed project `DESIGN.md` locks tokens; downstream `design-file` can extract/record new selections into `DESIGN.md`.
  - `deterministic-design-audit`, `design-review`, `interface-polish`, `surface-polish` (complementary downstream): standalone audits and micro-surface/frame polish on existing screens.
  - `visual-direction` and `scroll-storytelling` (mutually exclusive): public marketing/scrollytelling page builders; declared in `conflicts`.
  - Evidence: `.agents/skills/unparalleled-ui/**` and `.agents/skills/unparalleled/**` at `48caf5d8`, harmonized on 2026-12-11.
