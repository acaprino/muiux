---
id: deterministic-design-audit
role: deterministic-design-audit
resumable: true
when: —
after: []
outputs: ["wasm_audit_report", "measured_polish_changes"]
checks: ["existing_system_detected_first", "wasm_audit_executed", "rendered_captures_or_limit_stated", "report_only_unchanged", "before_after_counts_and_identity_preserved"]
intent_checks: {"unparalleled.wasm-audit": ["existing_system_detected_first", "wasm_audit_executed", "rendered_captures_or_limit_stated", "report_only_unchanged"], "unparalleled.measured-polish": ["existing_system_detected_first", "wasm_audit_executed", "rendered_captures_or_limit_stated", "before_after_counts_and_identity_preserved"]}
intents: [{"id": "unparalleled.wasm-audit", "description": "Run a report-only deterministic Rust/WASM design audit (audit.mjs across CSS, HTML, JS/TSX, and Playwright captures) plus optional runtime motion inspection (inspect-motion.mjs) and design-sync check: report blocker/major/minor counts across contrast, type scale, spacing rhythm, color discipline, motion safety, WCAG 2.2, copy cliches, and negative space without editing files.", "excludes": ["Auditing an HTML file and immediately fixing findings in place across 4 LLM review passes belongs to design-review.", "Grading an external live URL's design system into an A+-F badge or battle with designlang belongs to site-design-assessment.", "Inspecting DESIGN.md formatting or interface drift against a zero-slop-design DESIGN.md belongs to design-file-inspection.", "Fixing the findings reported by the WASM audit is unparalleled.measured-polish."]}, {"id": "unparalleled.measured-polish", "description": "Polish an existing website or app UI in place without changing its visual identity, driven by before/after Playwright captures and deterministic WASM audit counts: snap off-scale type and spacing onto the detected system grid, fix contrast/focus/label blockers, tokenize raw color literals, harden CSS/JS motion and prefers-reduced-motion, and clean copy buzzwords.", "excludes": ["Overhauling a page's visual identity, layout premise, or brand direction belongs to bespoke-website (upgrade) or bespoke-app-ui.", "Scored 1-10 craft climbing with virtual-clock frame-diff plots on micro-interactions belongs to interface-polish.", "Focused CSS/SVG concentric border-radius, forced-colors shadow rings, and icon stroke/RTL recipes belong to surface-polish."]}]
tools: [{"name": "shell", "purpose": "Run packaged Node.js engines in <package_root>/scripts/unparalleled/.agents/skills/ (unparalleled/scripts/{detect-design-system,audit}.mjs and unparalleled-website/scripts/{capture,check-contrast,check-design-sync,inspect-motion}.mjs). audit.mjs executes unparalleled_audit.wasm locally with zero network calls; capture.mjs --install downloads Playwright/Chromium from npm to ~/.cache/unparalleled/playwright when missing.", "required": true}, {"name": "file-access", "purpose": "Read project CSS, HTML, JS/TSX, and token files; unparalleled.measured-polish also edits styles, markup, motion branches, and copy in place while respecting do-not-edit design-system files.", "required": true}, {"name": "image-inspection", "purpose": "Inspect 1440px, 768px, 390px, and reduced-motion screenshots (and side-by-side round-1 vs round-2 captures for measured polish).", "required": false}]
hooks: []
conflicts: []
reads: ["design_file", "design_tokens", "palette", "typography", "aesthetic_direction", "constraints", "motion-spec", "reduced-motion", "design_reasoning_kit"]
---
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->

# Deterministic Design Audit & Measured Polish (Rust/WASM audit, motion telemetry and system-snapped polish)

Audits or polishes a codebase's CSS, HTML, component scripts and rendered Playwright viewports with the deterministic Rust/WASM `unparalleled_audit.wasm` engine and `inspect-motion.mjs` telemetry, keeping existing visual identity and design-system tokens intact. `<UP>` below stands for `<package_root>/scripts/unparalleled/.agents/skills/unparalleled`, `<UW>` for `<package_root>/scripts/unparalleled/.agents/skills/unparalleled-website` and `<UI>` for `<package_root>/scripts/unparalleled/.agents/skills/unparalleled-ui`.

## Behavior

`<UP>/commands/{audit,polish,motion}.md`, `<UI>/workflows/audit-ui-accessibility.md`, `<UW>/workflows/art-direction-audit.md` and `<UP>/references/{existing-design-system,wcag-checklist,art-direction-polish,motion-engineering}.md` are the full version of this method. Open only the file the active intent needs; where this body and an original differ, the original wins, except for the changes listed under Sources. Keep working directory at the **project root**.

1. **Detect the existing design system first** (`<UP>/references/existing-design-system.md`).
   - Run `node "<UP>/scripts/detect-design-system.mjs" . --json` (and read any confirmed project `DESIGN.md`, `design_tokens`, `design_reasoning_kit` or recorded `palette`/`typography`).
   - When an established system or confirmed project `DESIGN.md` exists, judge and snap against **its** tokens, type scale and spacing base, never edit files listed under `"Do not edit"` (or `DESIGN.md`), and route any needed token change to `.unparalleled/system-proposals.md`.
2. **Capture rendered viewports and motion telemetry (when a browser is available).**
   - For report-only work redirect every evidence path below to a temporary directory outside the project.
   - Serve or point at the built page/HTML and run `node "<UW>/scripts/capture.mjs" --url <url-or-file> --out .unparalleled/audit --round 1` (use `<UI>/scripts/capture.mjs` for app screens; add `--reduced-motion` when checking motion, and `--install` once after stating source/destination if Playwright is missing).
   - When auditing or debugging runtime animations, scroll triggers or reference choreography, also run `node "<UW>/scripts/inspect-motion.mjs" --url <url-or-file> --out .unparalleled/motion [--steps 24] [--reduced-motion] [--frames "<selector>" --action hover|click|scroll]` to inspect active CSS/Web Animations, GSAP/ScrollTrigger timelines and scroll-scrubbed properties. If no browser/Playwright can run, state plainly that the rendered half is unverified.
3. **Run the deterministic Rust/WASM audit** (`<UP>/commands/audit.md`).
   - Execute `node "<package_root>/capabilities/tools/check-design.mjs" --css "<css-glob>" --html "<html-glob>" --scripts "<js-ts-tsx-glob>" [--capture .unparalleled/audit/round-1] [--expect <brandkit.json>] --json --out .unparalleled/audit/before.json`.
   - With captures, pass `--capture <round-dir>` to `check-design.mjs`. For a primary action add `--url <same-url-or-file> --action "<unique CSS selector>"` to check visibility across the captured widths. Inspect 320 and 390 px, keyboard focus and reduced motion. Report the combined verdict, layout issues and original WASM counts separately. Missing measurements stay unverified. A WASM pass alone cannot clear a layout failure.
   - Open captured screenshots and verify keyboard Tab/focus visibility and `prefers-reduced-motion`.
   - **If `unparalleled.wasm-audit` (report-only):** change no project files. Report in plain words (`<UI>/templates/client-report.template.md`): verdict and blocker/major/minor counts (never framing arithmetic scores as an aesthetic grade), the top 3 visitor-impacting findings with file/line or capture evidence, what static/automated checks cannot see, and record `measured_polish_changes` as `{"files_changed": []}`.
4. **Fix in leverage order and re-measure (`unparalleled.measured-polish`, `<UP>/commands/polish.md` and `<UP>/commands/motion.md`).**
   - Infer `audit_expect` from the locked system (or from `before.json`'s `dimensions.typography.best_fit` and `dimensions.spacing.detected_base_px` when no system exists, saved to `.unparalleled/brandkit.json`). Preserve identity (colours, font families, layout structure, voice; ask before any identity-altering change).
   - Fix in order: (1) **Blockers**: contrast (`check-contrast.mjs`), accessible names, visible focus, zoom lock, form labels; (2) **Type**: collapse near-duplicate sizes onto the scale, `clamp()` display type, body line-height `1.45–1.7`, display `0.9–1.2`, lift text `< 12px`; (3) **Rhythm**: snap spacing to base grid (`section gap ≥ 4× component gap` on public pages); (4) **Color discipline**: move raw literals into tokens, tint pure `#000`/`#fff` unless deliberate; (5) **Motion** (`commands/motion.md`, `references/motion-engineering.md`): transition named `transform`/`opacity` properties only (respecting recorded `motion-spec`), wrap GSAP timelines in `gsap.matchMedia()` and add CSS/JS `prefers-reduced-motion` branches, wire Lenis to ScrollTrigger when both exist; (6) **Copy**: replace buzzwords with verified facts, clarify vague CTAs, fix `<title>` and meta description; (7) **Public-page craft** (`references/art-direction-polish.md`): subtract clutter that does not pay rent while keeping identity intact.
   - Rebuild, capture `--round 2`, run `node "<package_root>/capabilities/tools/check-design.mjs" --capture .unparalleled/audit/round-2 --expect .unparalleled/brandkit.json --json --out .unparalleled/audit/after.json`, compare round-1 and round-2 captures side by side (reverting any visual regression), and report before/after finding counts. Record `wasm_audit_report` and `measured_polish_changes`.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. Return both required output keys as JSON strings. For a mapped step, submit them through the coordinator's `step` or `record` command with the step's `map_id` and `capability`. Read earlier outputs from `recorded_outputs` or `<state_dir>/map.md` only. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `wasm_audit_report` `{"verdict": "pass|attention|fail|unverified", "wasm_verdict": "...", "layout_issues": [], "counts_before": {}, "counts_after": "...|null", "top_findings": [], "rendered_verified": true}`, `measured_polish_changes` `{"files_changed": [], "system_bound": false}`.

## Specifics

- **System and `DESIGN.md` authority.** Confirmed values in a project `DESIGN.md` (not starter/reference), recorded `design_tokens`, `palette`, `typography`, `aesthetic_direction`, `motion-spec` or locked design-system files are respected and never overwritten; conflicts with locked tokens are reported in `.unparalleled/system-proposals.md`.

## Checks

- **existing_system_detected_first**: `detect-design-system.mjs` (and any project `DESIGN.md`) ran before auditing or inferring scales, and locked/do-not-edit files were respected.
- **wasm_audit_executed**: `audit.mjs` (`unparalleled_audit.wasm`) ran on the target CSS, HTML and script files with actual blocker/major/minor counts recorded (never presented as a subjective beauty grade).
- **rendered_captures_or_limit_stated**: Playwright viewport captures (and `inspect-motion.mjs` when motion was inspected) were opened alongside keyboard/reduced-motion checks, or unavailability was stated plainly without claiming rendered measurement.
- **report_only_unchanged**: no project source or token file was modified during `unparalleled.wasm-audit`.
- **before_after_counts_and_identity_preserved**: `before.json` and `after.json` audit counts and round-1/round-2 captures were compared, blockers were resolved (or justified), and visual identity remained visibly unchanged.

## Sources

- AI intent mapping: `unparalleled` (`commands/audit.md`, `commands/polish.md`, `commands/motion.md`, `engine/audit/{index.mjs,unparalleled_audit.wasm}`, `engine/cliches.json`, `scripts/{audit,detect-design-system}.mjs`, `references/{existing-design-system,wcag-checklist,art-direction-polish,motion-engineering}.md`) and discipline workflows/scripts (`unparalleled-ui/workflows/audit-ui-accessibility.md`, `unparalleled-website/workflows/art-direction-audit.md`, `scripts/{capture,check-contrast,check-design-sync,inspect-motion}.mjs`) → `unparalleled.wasm-audit` and `unparalleled.measured-polish`.
- Source: unparalleled (`Phantom-Con-Artist/unparalleled-skillset@48caf5d8`, commit `48caf5d8e6766fb1799e4c2dca9cd0c50a671840`, pin `static`, MIT, Copyright (c) 2026 Subhradeep Sarkar; `unparalleled_audit.wasm` compiled from MIT `packages/audit/` in the same commit). Packaged under `<package_root>/scripts/unparalleled/.agents/skills/`.
- Changes for coexistence (ADR-0017):
  - The WASM score can miss browser findings. Run the pinned WASM through capabilities/tools/check-design.mjs to retain its verdict and combine it with the capture and primary action checks.
  - `/unparalleled audit` is exposed as typed shortcut `muiux-audit`; `/unparalleled polish` and `/unparalleled motion` route through `unparalleled.measured-polish` by meaning.
  - Evidence outputs default to `.unparalleled/audit/` so project root stays clean, and confirmed project `DESIGN.md` / recorded `motion-spec` take precedence over inferred defaults (package authority rules of 2026-11-12 and 2026-11-17).
- Runtime dependencies: Node.js 20+ (WebAssembly built-in) for `audit.mjs` and `detect-design-system.mjs`; optional Playwright + Chromium for `capture.mjs`, `check-design-sync.mjs` and `inspect-motion.mjs`. No API keys. Hooks: none.
- Relations:
  - `design-review` (beside / complementary): `design-review` runs 4 qualitative LLM passes on HTML and edits in place; `deterministic-design-audit` runs the deterministic Rust/WASM static + capture parser (`audit.mjs`) and `inspect-motion.mjs`, either standalone (`unparalleled.wasm-audit`) or for before/after count-verified identity-preserving polish (`unparalleled.measured-polish`).
  - `interface-polish` and `surface-polish` (beside): 1–10 craft climbing with virtual-clock frame-diff plots (`interface-polish`) and CSS/SVG concentric-radius/shadow/icon recipes (`surface-polish`).
  - `site-design-assessment` and `design-file-inspection` (beside): external live-URL grading with `designlang` and zero-slop `DESIGN.md` drift inspection respectively.
  - `design-reasoning`, `bespoke-website`, `bespoke-app-ui` (same source, upstream): `reads` `design_reasoning_kit`, and audits/polishes pages built by any website or UI capability.
  - Evidence: `.agents/skills/unparalleled/{commands/{audit,polish,motion}.md,engine/audit/**,scripts/**}` at `48caf5d8`, harmonized on 2026-12-11.
