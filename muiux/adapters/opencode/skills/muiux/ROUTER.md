# MUIUX AI routing catalog

Intake and harmonization AI derive and normalize intents from sources; the host AI interprets requests using capability descriptions and exclusions. IDs are data, not a Python taxonomy. `when` holds stack constraints; `-` is not activation.
Tool/hook metadata grants no permissions; native registration is declared in delivery.json.
Merges and edges need source-grounded reasons. GUIDE.html illustrates, never classifies.

| id | role | when | after | outputs | intents |
|---|---|---|---|---|---|
| visual-direction | art-direction | — | — | offer, page_outline, palette, typography, layout, constraints, page | ui.visual-direction, ui.landing-strategy |
| tactile-visual-assets | tactile-visual-assets | — | — | tactile_direction, tactile_assets | tactile.static, tactile.moving |
| shader-effects | shader-effects | — | — | shader_effect | shaders.webgpu |
| bespoke-website | bespoke-web-direction | — | — | bespoke_site_direction, bespoke_site | unparalleled.bespoke-site, unparalleled.site-copy |
| reference-design | inspiration-led-design | — | — | reference_brief, reference_design | designtaste.moodboard, designtaste.reference-page, designtaste.reference-piece |
| scroll-storytelling | scroll-storytelling | — | — | scroll_moment, scroll_page, handoff_prompt | ui.scroll-page, ui.scroll-handoff |
| design-guidance | design-guidance | — | — | design_candidates, stack_guidance | ui.design-guidance |
| canvas-design | canvas-design | — | — | foundations, component_map, screen_plan | ui.canvas-design |
| aesthetic-direction | aesthetic-direction | — | — | aesthetic_direction, direction_sample | ui.aesthetic-direction |
| design-reasoning | design-reasoning | — | — | intent_read, design_reasoning_kit | unparalleled.intent, unparalleled.wada-palette, unparalleled.reasoning-kit |
| bespoke-app-ui | application-ui-engineering | — | — | app_ui_direction, app_ui_surface | unparalleled.app-ui |
| wireframe | lofi-exploration | — | — | wireframe_file, wireframe_decision | ui.wireframe-exploration |
| ui-prototype | prototype-authoring | — | — | prototype_plan, prototype_file, prototype_verification | ui.interactive-prototype |
| design-options | design-options | — | — | options_file, options_summary | ui.design-variations, ui.tweak-controls |
| design-system-extract | design-system-extraction | — | — | design_tokens, component_inventory | ui.token-extraction, ui.component-inventory |
| design-review | design-review | — | — | review_findings, review_fixes | ui.accessibility-audit, ui.generic-look-check, ui.hierarchy-rhythm-review, ui.interaction-states, ui.polish-pass |
| deterministic-design-audit | deterministic-design-audit | — | — | wasm_audit_report, measured_polish_changes | unparalleled.wasm-audit, unparalleled.measured-polish |
| layout-structure | layout-structure | — | — | layout_changes, layout_report | ui.layout-structure, ui.layout-review |
| surface-polish | surface-polish | — | — | surface_changes, surface_report | ui.surface-polish, ui.surface-review |
| interface-polish | interface-polish | — | — | polish_changes, polish_report | ui.craft-polish, ui.craft-review |
| color-critique | color-critique | — | — | color_critique, color_previews | ui.color-critique |
| ux-flows | ux-flow-architecture | — | — | use_cases, screen_map, flow_diagrams, ux_wireframes, ux_handoff | ui.ux-flows |
| ux-laws | ux-laws | — | — | ux_changes, ux_report | ui.ux-laws, ui.ux-laws-review |
| design-tips | design-tips | — | — | tips_changes, tips_report | ui.design-tips, ui.design-tips-review |
| interaction-motion | interaction-motion | — | — | interaction_changes, interaction_report | ui.interaction-motion, ui.interaction-review |
| motion-principles | motion-spec | — | — | motion-spec, reduced-motion | ui.motion-design |
| gsap-scrolltrigger | scroll-code | stack:gsap | — | code-patch, scroll-verified | ui.scroll-animation |
| css-scroll | scroll-code | stack:css-only | — | code-patch, scroll-verified | ui.scroll-animation |
| scroll-checkpoint-audit | scroll-verification | — | — | scroll_checkpoints, scroll_audit_report | ui.scroll-checkpoint-audit |
| design-file | design-file-authoring | — | — | design_brief, design_file | design-file.brief, design-file.create, design-file.extract, design-file.update |
| design-file-apply | design-file-implementation | — | — | design_application | design-file.apply |
| design-file-inspection | design-file-inspection | — | — | design_inspection_report | design-file.document-review, design-file.interface-drift, design-file.accessibility-inspection |
| design-file-integration | design-file-integration | — | — | token_export, design_code_checks | design-file.token-export, design-file.code-checks |
| brand-identity | brand-identity | — | — | brand_guidelines, brand_tokens, brand_audit | ui.brand-guidelines, ui.brand-audit |
| banner-design | banner-design | — | — | banner_directions, banner_assets | ui.banner-design |
| mobile-app-icon | mobile-app-icon | — | — | app_icon_artwork | ui.app-icon, ui.app-icon-preview |
| play-feature-graphic | play-feature-graphic | — | — | play_feature_artwork | ui.play-feature-graphic, ui.play-feature-graphic-preview |
| snapai-config | provider-configuration | — | — | snapai_configuration | ui.snapai-config |
| site-design-extraction | live-site-design-extraction | — | — | site_design_language | designlang.extract, designlang.site-system |
| site-design-handoff | site-design-handoff | — | — | site_design_handoff | designlang.pack, designlang.brand-book, designlang.studio |
| site-design-assessment | site-design-assessment | — | — | site_design_assessment | designlang.grade, designlang.battle, designlang.dna, designlang.diff |
| site-design-derivation | site-design-derivation | — | — | derived_site_design | designlang.remix, designlang.theme-swap, designlang.pair |
| design-fidelity | reproduction-fidelity | — | — | fidelity_report | designlang.verify, designlang.clone-fidelity, designlang.fidelity-gallery |
| bundle-size-sentinel | bundle-analysis | — | — | bundle_report | bundle.dependency, bundle.measure |

## Runtime contract

1. `plan` returns `classification-required`, the compact catalog and
   `prompts/classify.md`. The host AI supplies a reasoned classification.
2. The AI selects capability/intent pairs in execution order, or returns
   `no_match` or `needs_clarification`; Python never infers intent or falls back.
3. Python validates the decision against the task, catalog digest and stack,
   rejects incompatible/conflicting variants and orders explicit prerequisites.
4. Run one capability per step, skip prerequisites only when all their outputs
   are recorded, and execute the used capabilities' checks with real evidence.
5. Outputs and check results are submitted with the step's `map_id` and
   `capability`; Python rejects evidence for a replaced map or another step.
   Only the coordinator writes the map; helpers resolve under `<package_root>`.

## Harmonization record (re-harmonized 2026-11-10 against the pinned sources)

- No row has a mandatory prerequisite. Consumers start from existing work or stated behavior, reading earlier outputs when recorded; the AI orders selected producers and consumers. Forced edges had made hover timing run a website direction.
- 2026-11-19, owner decision: taste-skill is removed ("troppo prescrittiva e costrittiva"). visual-direction, which had merged it with landing-page-design and let it own the look, now follows landing-page-design alone: Part A is the strategy and copy, Part B the visual system. Its font list, hero gradient, Tailwind scale and tagline reveal had been scoped out only because the two sources contradicted each other; with no collision left they apply as written (ADR-0017). The user's explicit prompt wins over a rule and is recorded. Gone with it: the kit, the dealers, the browser checks, the finish gate and its Stop hook, the package's only active hook. Id, intents and outputs are kept.
- 2026-11-17: motion-design re-pinned to head 2e1f3c05: a request for a rendered animation file is handed to Creator MCP by the source's rules, inside motion-principles; no new role, output or edge.
- 2026-11-19: motion-design re-pinned to head d77a9fc8; `reference/export-and-render.md` now gives install commands per client and a per-client handoff. No role, output, edge or delivery decision changes.
- design-guidance (ui-ux-pro-max) is split out: guidance for any interface, app screens included; beside a recorded visual system its results are candidates.
- canvas-design (figma-design until 2026-11-19, owner decision: generic, not bound to Figma) serves Figma, FigCraft or another canvas editor through the host's integration; the source's design rules are unchanged. It keeps a recorded pairing and palette as the user's choice. One conditional prerequisite in `needs`: visual-direction, only for a new landing page with no outline; the runtime AI judges it per task.
- motion-principles follows the source tables; a recorded motion budget overrides its three-layer rule. GSAP and CSS scroll are variants of one outcome; only the stack differs. css-scroll has no upstream source (Muro-authored).
- visual-direction is `resumable`: a site built section by section gets a map even as the only step (2026-11-11, ADR-0015).
- claude-design-system-prompt (2026-11-12, head 3c3ddb07; since 2026-11-22 release v1-design-prompt, same commit; 2026-11-30: `make-a-deck` dropped because HTML decks move to `mxplain`): a system prompt of twenty chapters and thirteen active skills become six roles loaded on demand. No text or hook from this source is session-wide (`delivery.json`): its persona, non-disclosure and chat-conduct lines and its own skill routing are dropped. Merged: the five review skills into design-review; variations/tweak panel into design-options; both extracts into design-system-extract; questions into briefs. aesthetic-direction conflicts with visual-direction (two owners of palette and type) and is a `needs` of ui-prototype only when nothing gives a look. A motion-spec overrides the transition band; design-guidance stays lookup/report.
- zero-slop-design v0.2.1 (2026-11-17): fourteen skills, four on-demand roles, nothing session-wide. design-file is the only writer of the brief and `DESIGN.md`; apply, inspection (report-only; its drift output is not `drift_report`) and integration (token export, code checks in CI) read it; no forced chain. Look authority, owner decision: the user's request in the turn, then a project `DESIGN.md` that is not a starter or a reference (minus `unresolved` and `proposed`), then tokens or a Master in the repository, then a direction recorded in the plan; candidates stay proposals. For visual-direction such a file is the user's explicit instruction; no building or reviewing step rewrites it. Its ban on unrequested tests governs interface checks in its steps.
- better-layout (2026-11-23, jakubkrehel/skills head 672ae44a: no release upstream): one on-demand role, layout-structure, a build and a review intent; nothing session-wide. Its hand-offs to sibling skills are not carried (owner took only better-layout); responsive limits as data stay design-file, accessibility stays design-review.
- charles-skills (2026-11-25, LemonFace0309/charles-skills head 9b79956b: no release upstream; the owner took five skills): five on-demand roles, nothing session-wide. interface-polish (charles-polish) scores a working interface, climbs it and verifies motion frame by frame, or reviews without edits; it is not a sixth pass of design-review, whose generic-look pass takes the hand-off the source gives to charles-unslop, and a recorded motion-spec or design file wins over its timings. color-critique (charles-color-analysis) measures, reports and previews; it writes no palette and no file of the project. ux-laws (charles-design-laws), design-tips (charles-design-tips) and interaction-motion (charles-ux-animation) each build or review a screen by their own procedure, with a findings table; design-guidance stays the lookup and its results stay proposals. Where sources give different numbers none is rewritten: a recorded design file, Master or motion-spec wins, then the step's own source, and a body names the value that satisfies both or reports the difference.
- scrolltide-ai-studio v1.0.0 (2026-11-28, MIT section via `license_section`; proprietary `library/**` excluded): two on-demand roles, `scroll-storytelling` (patterns + house style + handoff + optional remote Scrolltide MCP; conflicts with `aesthetic-direction`, `gsap-scrolltrigger`, `css-scroll`; reads `offer`, `page_outline`, `design_file`, `motion-spec`) and `scroll-checkpoint-audit` (standalone `scrollshot.mjs` Playwright scroll QA, no conflicts, works downstream of GSAP, CSS scroll and `visual-direction` while respecting recorded systems). Nothing session-wide.
- 2026-11-29: Antigravity CLI (`agy`) is a host of the release (factory ADR-0039), with no package wiring. Details in motion-principles.
- 2026-11-30, owner decision: MUIUX is created as a standalone Design/UX/UI Muro plugin split out from MPilot (9 sources, 7 entries, 24 capabilities, zero session policy). `html-deck` (`make-a-deck.md`) is excluded because HTML slide decks move to `mxplain`.
- 2026-11-30, owner decision: MUIUX absorbs `ux-flow-designer` (MIT, head `4d2052b3`) as `ux-flows` (resumable, under `muiux-ux`), and re-pins `ui-ux-pro-max` from `v2.15.0` to head `1edeab8d` to absorb `brand` (`brand-identity`, with `generate-tokens.cjs`) and self-contained `banner-design` (`banner-design`) under a new `muiux-brand` entry (plus upgraded `preview.py` / `--rtl` / 141 UX rules in `design-guidance`). Nothing session-wide.
- 2026-11-30, owner decision: MUIUX absorbs `better-ui` (`jakubkrehel/skills`, MIT, head `672ae44a`, same commit as `better-layout`) as `surface-polish` (`ui.surface-polish`, `ui.surface-review`, under `muiux-polish`): concentric border radius (`outer = inner + padding + borderWidth`), optical alignment, layered shadow rings with `forced-colors` fallback border, pure black/white inset image outlines, touch hover gating, overlay `overscroll-behavior: contain`, icon stroke-to-text weight, `currentColor` states, outline/fill pairs and RTL icon mirroring. `layout-structure` now hands radius, shadows and directional icon mirroring here; `interface-polish` keeps scored climb and frame-by-frame motion proof; `design-review` keeps accessibility; `interaction-motion` keeps icon-swap cross-fade animation. Nothing session-wide.
- 2026-12-01, ADR-0041/0042 pass: compacted 29 intents >280 chars, added explicit JSON shapes to Output handoff across all 28 capabilities, gave `muiux-design-file` headroom below 1,024 chars, tightened `plugin.description`, and added `trigger-eval-cases.json`. `html-deck` stays permanently removed.
- designlang v13.4.1 (2026-12-06, Manavarya09/design-extract; the tag is npm `latest`, its GitHub Releases page stops at v13.3.2): the extract-design skill and fourteen commands become five on-demand roles under `muiux-design-language`, each running `npx designlang@13.4.1`; nothing session-wide. Typed commands kept: `muiux-extract`, `muiux-fidelity`; the other twelve are dropped as menu cost. The MCP server (17 tools) is dropped: the plugin's procedures call none of them. Own output keys, not `design_tokens`: a measured site is often a reference, and readers of `design_tokens` treat it as the product's own system. Coexistence: the `<prefix>-DESIGN.md` draft and agent-rule files stay in the output folder (`design-file` stays the only writer of `DESIGN.md`); captures of `--full` without agent rules take its four capture flags. The name `extract-design` stays absorbed by `muiux-design-file` (zero-slop-design's skill of that name); this plugin is named `designlang`.
- Link site-design-extraction → design-file: wired, `reads` `site_design_language` (source data, `proposed` until confirmed).
- Link site-design-extraction ↔ design-system-extract: beside for a live URL, by exclusions; not wired, a measured site is not the product's `design_tokens`.
- Link site-design-extraction → canvas-design: not wired; the Figma variables file is imported by the user's choice.
- Link site-design-handoff → brand-identity: wired, `reads` `site_design_handoff` (evidence, proposals to confirm).
- Link site-design-handoff ↔ design-file-integration: beside, by exclusions; the exported tokens come from different sources.
- Link site-design-assessment ↔ design-review: beside, by exclusions; a grade fixes nothing, no data flow.
- Link site-design-derivation ↔ design-options: beside, by exclusions; live sites versus the user's own screen.
- Link site-design-derivation → color-critique: not wired; a swap's preview is critiqued as any visual the user points at.
- Link design-fidelity ↔ design-file-inspection: beside, by exclusions; interface drift's reference is the project's `DESIGN.md`.
- Link design-fidelity → interface-polish: not wired; a correction plan is fixed in the clone's code.
- Within designlang: `site-design-handoff` `needs` an extraction only for the studio when none exists (`/studio`'s own rule).
- designtaste (2026-12-09, ethanplusai/designtaste@6abea81c, static: no release upstream): one on-demand role, `reference-design` (`resumable`, under `muiux-reference-design`, absorbing `designtaste` and `design-taste`), covering live-website inspiration curation and `dt_...` moodboards (`designtaste.moodboard`), reference-anchored page builds/redesigns (`designtaste.reference-page`), and single-section/component borrowing (`designtaste.reference-piece`) via `extract-style.mjs` and browser DOM/hover snippets; nothing session-wide. Coexistence: Step 5 (`BRAND.md`, `/brand`, editing `AGENTS.md`/`CLAUDE.md`) runs only when explicitly asked, keeping `design-file` the sole writer of `DESIGN.md` and `brand-identity` of `docs/brand-guidelines.md`; remote zero-auth `designtaste-mcp` (`https://designtaste.wtf/api/mcp/`) stays an optional tool, not registered session-wide.
- Links for reference-design: conflicts with `aesthetic-direction`; beside `visual-direction` (`ui.visual-direction`) on full-page look and wired downstream of `visual-direction` (`ui.landing-strategy`) via `reads` `offer`, `page_outline`; wired downstream of `design-file` via `reads` `design_file`; wired upstream of `design-file` and `brand-identity`, which both `reads` `reference_design` as proposals; beside `design-guidance` (live sites vs CSV lookup) and `site-design-extraction` / `site-design-derivation` / `design-fidelity` (building the user's page vs standalone `designlang` exports/studies/scores; not wired to `site_design_language`).
- unparalleled (2026-12-11, Phantom-Con-Artist/unparalleled-skillset@48caf5d8, static, MIT): four on-demand roles (`design-reasoning`, `bespoke-app-ui`, `bespoke-website`, `deterministic-design-audit`) under `muiux-bespoke-craft`, plus typed shortcuts `muiux-intent` and `muiux-audit`; nothing session-wide (`lib/hook.js` dropped; `packages/studio-*` omitted; `packages/color-intelligence` omitted because its nested `LICENSE` alters Apache-2.0 Section 8 `consequential` → `exemplary`, using packaged Node Sanzo Wada/contrast scripts or external `color-intelligence` on `PATH`). Coexistence: working artifacts default to `.unparalleled/` so `design-file` stays the sole writer of `DESIGN.md` and `brand-identity` of `docs/brand-guidelines.md`; confirmed `DESIGN.md` triggers `system-bound` mode (`detect-design-system.mjs`).
- Links for unparalleled: `design-reasoning` feeds `bespoke-website`, `bespoke-app-ui`, `deterministic-design-audit`, `design-file` (`reads` `intent_read`, `design_reasoning_kit` as proposals) and `brand-identity` (`reads` `design_reasoning_kit` as proposals), and stands beside `aesthetic-direction` and `color-critique`; `bespoke-website` conflicts with `aesthetic-direction`, stands beside `visual-direction` (`ui.visual-direction`), `scroll-storytelling` and `reference-design`, and `reads` `offer` and `page_outline` from `visual-direction` (`ui.landing-strategy`); `bespoke-app-ui` conflicts with `visual-direction` and `scroll-storytelling`, stands beside `ui-prototype` (production data-dense UI vs single-file HTML mockup), and `reads` `ux_handoff`, `screen_map`, `wireframe_decision` and `aesthetic_direction`; `deterministic-design-audit` stands beside `design-review`, `interface-polish`, `surface-polish` and `site-design-assessment`.
<!-- Dependencies are judged at runtime (ADR-0007). Open gaps: the host starters and tools named by claude-design-system-prompt are not packaged. -->

- Modern Web Guidance v1.0.4 adds native patterns inside layout-structure, ui-prototype, interaction-motion, design-review and css-scroll. Preserve current stack selection, read-only review boundaries, motion direction and fallback evidence. No additional discovery entry.

### Tactile artwork and WebGPU, 2026-12-12

- The owner’s tactile-visual-assets steps 1–5 provide material direction, production layers and stills. Shaders v5.0.1, Composing an effect, supplies the separate rendering stage under muiux-bespoke-craft. The conditional need triggers one earlier artwork step only for a newly commissioned concept or kit. A supplied photo and an explicit optical instruction suffice for a direct effect. A matching still must survive failed WebGPU. A double finish, lost copy area or invisible fallback disproves the handoff.
- The tactile brief reads approved brand tokens and the design file (ui-ux-pro-max and zero-slop-design), the landing outline and constraints (ai-design-skills), and the Unparalleled design-reasoning output where available. Shaders reads the same brand and layout constraints. Both honor motion-design timing and reduced motion. A static cutout or a CSS sheen costs no GPU call. A dedicated material loop stays with tactile-visual-assets, including its web fallback. General file exports stay with motion-principles.
- Bespoke-website (Unparalleled, build step), visual-direction (landing-page-design, Part B) and scroll-storytelling (Scrolltide, chosen patterns) place existing art and compatible effects. Their own layout, scene, stack, scroll loop and contrast rules remain authoritative. Banner-design (ui-ux-pro-max, step 3) consumes tactile art and owns layout, type, platform safety and final exports. These optional reads add no prerequisite. Generation, editor and browser tools are used only within selected tasks.
- Leave existing responsibilities unchanged for SnapAI platform assets, designlang site measurement, DesignTaste live references, Claude prototypes, UX flows, layout and polish, Charles interaction feedback, GSAP scroll control and Modern Web Guidance native patterns. These do not imply commissioned artwork or a renderer. No generic style phrase, app screen or motion request enables decorative effects. No package-level hook, always-on rule or MCP server added.
- Discovery budget. The focused catalog summarizes the six bespoke procedures and the neighboring motion and campaign boundaries. Full methods, checks and the component list stay in their respective steps.

### Bundle Size Sentinel, 2026-12-14

- Before adding a dependency covers the cost of a proposed browser import. Measure the build handles existing or requested JS/CSS output. File size and gzip evidence live here. Layout and WASM design review, interaction timing and renderer frame rate stay with their owners.
- A page, app screen, scroll page or shader implementation can identify the changed code for a requested measurement. For an explicit before/after request, capture a baseline first and compare the rebuilt output after the change. Evidence of a new dependency alone cannot prove how much it added. No automatic build step for routine design.
