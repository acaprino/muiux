---
id: layout-structure
role: layout-structure
when: —
after: []
outputs: ["layout_changes", "layout_report"]
checks: ["surface_read_in_full", "detection_patterns_checked", "failures_shown", "project_tokens_used", "stress_verification_stated", "report_in_source_format"]
intent_checks: {"ui.layout-structure": ["surface_read_in_full", "detection_patterns_checked", "project_tokens_used", "stress_verification_stated"], "ui.layout-review": ["surface_read_in_full", "detection_patterns_checked", "failures_shown", "project_tokens_used", "stress_verification_stated", "report_in_source_format"]}
check_conditions: {"project_tokens_used": "The project has a spacing scale, a density system or tokens of its own."}
intents: [{"id": "ui.layout-structure", "description": "Build or repair layout structure in code so it holds across resize, translation, and RTL: spatial grouping, shared edges, logical properties, reading order, hidden-content cues, mobile safe areas, and container queries. Starts also from the symptom: a layout that breaks, clips or scrolls sideways on a narrow screen, at zoom, or with longer translated or right-to-left text.", "excludes": ["Recording responsive limits, breakpoints or spacing tokens as data in a DESIGN.md is design file authoring; implementing interface changes from a design file is design file application.", "Contrast, keyboard reach, focus and target sizes are the accessibility audit of design review.", "Concentric border radius, elevation shadows, optical alignment, image outlines, icon strokes and directional RTL icon mirroring are surface polish.", "Choosing the look, palette, typefaces or the structure of a landing page is visual direction; low-fidelity layout sketches are wireframes.", "Animation and scroll behaviour are motion; edits inside a design tool's canvas file are canvas design.", "Which elements a screen needs and which signal groups them by task, law by law, are the UX laws."]}, {"id": "ui.layout-review", "description": "Review interface code for layout failures (320px/200% zoom clipping, track overflow, fixed text heights, viewport queries in components, broken RTL mirroring, missing scroll cues) and report located findings with a verdict.", "excludes": ["A review of a change's logic, correctness or complexity is engineering review.", "The generic-look, interaction-states and polish passes, and the accessibility audit, are design review.", "A located review of concentric radii, shadow rings, image outlines, hover gating, overlay scroll containment or icon craft is surface polish.", "Fixing what the review finds is the structure intent and starts only when the user asks for it."]}]
tools: [{"name":"file-access","purpose":"Read the interface code with its styles and tokens; the structure intent also edits it in place.","required":true},{"name":"browser","purpose":"Render the page to check every supported width, 320px, 200% zoom and the RTL mirror. Without one the static checks run and the rest is reported as not verified.","required":false}]
hooks: []
conflicts: []
reads: ["design_file", "design_tokens", "layout", "constraints"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Layout Structure (build, repair and review)

Sets how an interface is grouped, aligned, ordered and made to adapt, then stress-tests the result by resizing, translating and mirroring it. The method is `<package_root>/scripts/better-layout/SKILL.source.md`; recipes are in `grouping-and-alignment.md` and `spacing-and-adaptivity.md` beside it, the report format in `reporting.md`. Open a packaged original only at the section a step names. The original is the full version and wins where this body differs, except for the changes listed in the Sources section.

## Behavior

Resolve `$MW` from the returned `package_root` as `<package_root>/scripts/modern-web-guidance/guides`. Open only the relevant local sections below. Ignore installation and retrieval commands in examples. Check dated support advice against project targets and current MDN or Baseline data. Keep a working base path if support is uncertain. Use experimental APIs only by explicit opt-in.

For an adaptive component consult `$MW/css/size-aware-styling.md` and `$MW/css/css-layout.md`. Place inline-size containment on an appropriate ancestor, query a descendant and vary the parent width independently of the viewport. For page-wide breakpoints open `$MW/css/responsive-design.md`. For data tables use `$MW/ui-atoms/responsive-table.md`, preserve programmatic header associations and full cell values, and test the scroll region and sticky headers at zoom. Keep generated labels supplementary. During review, describe failures and proposed repairs without edits.

1. **Read the surface.** Take the file or component the user names; failing that, the most recently modified interface file; if unclear, ask. Read it with the styles, tokens and components it references. Write every fix in the project's own styling system, never a second one beside it. The numbers below apply only where the project has no spacing scale or density system; where it has one, use its tokens, and a recorded `design_tokens`, `design_file` or `layout` governs.
2. **Set the structure** (`ui.layout-structure`), by the principles of the method (`SKILL.source.md`, one section each; open the section and its recipe when the case needs it):
   - **Group with space**, shapes second, separator lines last and only where space cannot carry the structure. The gap between groups is at least 2× the gap within one (8px inside, 16px or more between).
   - **Controls look like controls**: a shape, a border, an underline or a consistent zone, never the styling of the static text beside them.
   - **Shared edges**: a small set of alignment edges, one spacing step per nesting level (16px is a useful default).
   - **Logical properties** for anything that mirrors (`margin-inline-start`, `inset-inline-start`, `text-align: start`); physical left and right only for physical geometry such as safe-area insets.
   - **Order by importance**: the key content near the top and the leading edge, identifying content first and metadata and actions last. Visual order equals DOM order: no `order`, `row-reverse` or grid placement that moves content out of source sequence.
   - **One primary action per view**; with more than 3 secondary actions, put them behind a menu; prefer a short view that links deeper to a long one that shows everything.
   - **Hint at hidden content**: every off-screen or collapsed item has a visible cue (the project's own, a 16–32px peek, or a disclosure control), and a truncated value the user needs has a way to the full text that keyboard users reach.
   - **Clearance**: 12px between adjacent bordered or filled controls, 24px between the visible glyphs of borderless text and icon controls (counting each button's padding); compact layouts may use less while hit areas never overlap and the controls stay distinct.
   - **Insets and safe areas**: full-width buttons stay inside the layout margins (about 16px inline on mobile) unless they follow platform chrome, account for safe areas and stay distinguishable; backgrounds and media bleed to the edges, controls and text stay inside margins and safe areas. `env(safe-area-inset-*)` is non-zero only with `viewport-fit=cover`. A sticky header gets `scroll-padding-block-start` equal to its height.
   - **Hold structure until it breaks**: breakpoints come from the content, not device presets; keep the expanded layout until it stops fitting; prefer container queries for components; test the smallest and the largest supported sizes first.
   - **Plan for growth and clipping**: translated strings grow, short ones proportionally more, so a one-word button label is the riskiest text; size text boxes with `max-width` and `min-height`, never a fixed width or height, and let rows wrap; test with pseudo-localization and one long-string locale such as German; never place a critical action where resizing, zoom or scrolling clips it.
3. **Check the detection patterns**: go through every row of `## Before you finish` in `SKILL.source.md` against the code (an overflowing `1fr` track or flex child, `100vw`, `100vh` on a mobile full-height pane, fixed `height` on text, `@media` inside a reusable component, `container-type` without a definite width, safe-area insets without `viewport-fit=cover`, mixed logical and physical insets, `float: left`, `translateX` or `background-position: left` in mirrored UI, a sticky header without `scroll-padding-block-start`). The structure intent fixes each one it finds; the review intent reports it.
4. **Verify.** With a browser, check every supported width, 320px, 200% zoom and the RTL mirror. Without one, check logical against physical properties, container and media queries against the supported viewport list, and DOM order against visual order. Report every check you could not run as `Not verified`.
5. **Review** (`ui.layout-review`): report, do not edit. A finding needs a failure you can show (a clip, an overlap, a broken mirror, a misread group); a value that merely differs from a starting point is not one. Use the severity ladder and the table of `reporting.md`, group findings under the principle each violates, one row per root cause listing every location, and end with `Block` or `Approve`, never `Approve` for coverage you did not inspect. With nothing to report, write "No actionable layout findings" and the verification.
6. **Record** `layout_changes` (files and what changed; `none` for a review) and `layout_report` (the report; `none` for a structure pass that was not asked to report), and summarize what was verified and what was not.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. Return both output keys as JSON strings. For a mapped step, submit them through the coordinator's `record` command with the step's `map_id` and `capability`. Read earlier outputs from the step's `recorded_outputs` or `<state_dir>/map.md` only. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `layout_changes` `{"files_changed": ["..."], "rules_applied": []}`, `layout_report` `{"findings": [], "verdict": "..."}`.

## Specifics

- Severity (`reporting.md`): `HIGH` blocks content or an action at a supported viewport; clipping or overlap at 320px width or 200% zoom is always `HIGH`, as is truncated content with no way to the full value and content past a scroll edge or behind a disclosure with no visible cue. `MEDIUM` harms hierarchy, reading order or adaptability. `LOW` is isolated alignment or spacing polish.
- The source leaves radius, shadows and directional icon mirroring to `surface-polish` (in this package), hit areas and focus to `design-review`, animation to `motion-principles` / `interaction-motion`, and line length, text spacing, truncation mechanics, the words and the colour of the primary action to sibling skills of its repository that are not in this package (see Sources): this step does not apply their rules and says which of them it left out.
- Nothing is installed.

## Checks

- **surface_read_in_full**: the named file or component was read with the styles, tokens and components it references.
- **detection_patterns_checked**: every row of the detection table was checked against the code; those found are fixed (structure) or reported (review).
- **failures_shown**: every finding rests on a failure that can be shown (clip, overlap, broken mirror or misread group), not on a value that differs from a starting point.
- **project_tokens_used**: fixes use the project's spacing scale, density system and tokens; the source's starting numbers appear only where the project has none.
- **stress_verification_stated**: the checks run (widths, 320px, 200% zoom, RTL mirror, or the static equivalents) and every check not run reported as `Not verified`. For container-dependent layout include the tested parent widths and base layout, or the remaining verification gap.
- **report_in_source_format**: the report has severity, location, before, after and why, grouped under the violated principle, with a `Block` or `Approve` verdict, or "No actionable layout findings".

## Sources

- AI intent mapping: better-layout → ui.layout-structure (its principles, recipes and detection table, applied to the code) and ui.layout-review (its verification and `reporting.md`, a report without edits).
- Source: better-layout (jakubkrehel/skills@672ae44a, MIT, Copyright (c) 2026 Jakub Krehel; commit `672ae44ace6aaed65b86cbb1e2fd6fbea0e79578`, pin `static` since 2026-12-04, `head` before: the upstream has no release or tag). Opened at run time, by section, from `<package_root>/scripts/better-layout/`: `SKILL.source.md`, `grouping-and-alignment.md`, `spacing-and-adaptivity.md`, `reporting.md`. Selected from `skills/better-layout/` of the repository; the factory packages them without that prefix.
- Provenance: boraoztunc/skills carries an unmodified vendored copy of the family (its `NOTICE-jakubkrehel.md`); the pin is the original upstream. The `agents/` folder of the skill (an adapter file for other hosts) is excluded and was not read.
- Changes for coexistence (ADR-0017):
  - The frontmatter description is not an activation rule: the coordinator classifies by meaning (competing routing); the intent descriptions above replace it.
  - The hand-off to `better-ui` now points to `surface-polish` (imported 2026-11-30). The remaining hand-offs to better-accessibility, better-motion, better-typography, better-writing and better-colors name sibling skills this package does not carry: a step no host can run. The step names the concern and, for hit areas and focus, points to the accessibility audit of `design-review`, for animation to `motion-principles` / `interaction-motion`; for the rest it states what it did not apply. No rule of those absent skills is guessed.
  - "Under `better-interface`, its format governs instead" (`reporting.md`): better-interface is not in this package, so the format of `reporting.md` governs.
  - Added by the package: the review reports and edits nothing, and fixing what it found is the structure intent on request (one owner of `layout_changes`); the pair of output keys with `none` as the value a step does not produce (a step closes only with both keys).
- Runtime dependency: none; a browser is optional. Hooks: the selected files define none.
- Harmonized by: prompts/harmonizer.md (2026-11-23) — a new role. `design-review` holds the accessibility, generic-look, hierarchy-and-rhythm, states and polish passes on a design; this step owns layout structure in code (grouping, mirroring, narrow viewports, translation growth) and a located report in its own format. `design-file` records responsive limits as data and `design-file-apply` implements a recorded file; neither builds or reviews a layout from principles. No conflict: the outputs differ and a pass of one can follow the other.
- Harmonization 2026-11-25 (charles-skills, three more skills): `ux-laws` decides which elements a screen needs and how they group by task; its source gives the same "at least twice" for the gap between groups. This capability keeps how a layout holds when resized, translated and mirrored.
- Harmonization 2026-11-30 (better-ui intake): `surface-polish` joins as the sibling capability from the same upstream repository (`jakubkrehel/skills@672ae44a`), owning concentric radii, optical alignment, elevation shadows, image outlines, touch hover gating, overlay scroll containment and icon craft (including directional RTL icon mirroring), while this capability keeps spatial layout and spatial RTL.
- Relations:
  - `surface-polish` (complementary sibling, same upstream repo): concentric radii, elevation shadows and directional icon mirroring live there; spatial layout and spatial RTL stay here.
  - `design-file` (complementary, upstream): responsive limits are recorded there as data; `reads`.
  - `design-file-apply` (beside): it implements the recorded file; this holds a layout when resized, translated or mirrored.
  - `design-review` (beside): accessibility and visual hierarchy stay there.
  - Evidence: the `Source:` and `Harmonized by:` records of this section and of each neighbour named here, with the bodies' boundary lines; updated 2026-11-30 when `better-ui` (`surface-polish`) was imported from the same repository.

- Source: modern-web-guidance (GoogleChrome/modern-web-guidance@583b65a74d801452949eee62242c1e432b804b1e, release v1.0.4). [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance/tree/583b65a74d801452949eee62242c1e432b804b1e/skills/modern-web-guidance/guides) by GoogleChrome and contributors. Local guides reproduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), code under Apache-2.0. Original credits including MDN and standards bodies in `<package_root>/scripts/modern-web-guidance/README.md`, License. This workflow adapts the method and keeps the original guide files intact.
- Relations: These guides refine ui.layout-structure and ui.layout-review. Better Layout owns spacing and breakpoints. Native CSS implements those choices and design-review checks accessibility.
- Changes for coexistence (ADR-0017): these references supplement the named step on demand. Existing modes, tokens, visual hierarchy and motion constraints win. No new trigger, CLI, external requests for guide content or session policy.
