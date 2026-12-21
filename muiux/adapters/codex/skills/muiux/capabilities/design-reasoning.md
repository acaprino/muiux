---
id: design-reasoning
role: design-reasoning
when: —
after: []
outputs: ["intent_read", "design_reasoning_kit"]
checks: ["intent_engine_and_system_checked", "wada_or_roles_measured", "ledger_nine_steps_numeric", "brandkit_and_specimen_audited", "project_design_owners_protected"]
intent_checks: {"unparalleled.intent": ["intent_engine_and_system_checked"], "unparalleled.wada-palette": ["wada_or_roles_measured", "project_design_owners_protected"], "unparalleled.reasoning-kit": ["intent_engine_and_system_checked", "wada_or_roles_measured", "ledger_nine_steps_numeric", "brandkit_and_specimen_audited", "project_design_owners_protected"]}
check_conditions: {"brandkit_and_specimen_audited": "The codebase is not locked to an established design system (when system-bound, brandkit.mjs is skipped and inherited system values are recorded instead)."}
intents: [{"id": "unparalleled.intent", "description": "Interpret a brief with the offline 11-axis model, detect the design system and hand off vocabulary, cliche warnings, starting parameters and font candidates.", "excludes": ["Exclude prototype directions, DESIGN.md edits and full builds."]}, {"id": "unparalleled.wada-palette", "description": "Turn a pigment or brief into a screen palette from Sanzo Wada’s 348 combinations. Map dominant, support and accent roles with measured WCAG contrast.", "excludes": ["Existing palette critique and writing a design or brand file are separate steps."]}, {"id": "unparalleled.reasoning-kit", "description": "Run the 9-step numerical design ledger and verify brandkit.json, tokens.css and a one-page HTML specimen with WASM.", "excludes": ["Exclude DESIGN.md, brand guidelines and live-site brand books."]}]
tools: [{"name": "shell", "purpose": "Run the offline Node.js engines in <package_root>/scripts/unparalleled/.agents/skills/unparalleled/scripts/ (intent.mjs, detect-design-system.mjs, palette-library.mjs, ledger-check.mjs, brandkit.mjs, audit.mjs) and discipline contrast/palette helpers (check-contrast.mjs, score-palette.mjs, generate-tokens.mjs), plus optional external color-intelligence CLI on PATH when installed. None of the packaged scripts makes network calls or reads API keys.", "required": true}, {"name": "file-access", "purpose": "Inspect existing codebase design systems and write prompt-handoff.md, design-reasoning.md, brandkit.json, tokens.css, and specimen.html inside a dedicated working or brand folder without overwriting root DESIGN.md or unmanaged project tokens.", "required": true}, {"name": "question-form", "purpose": "Ask only about conflicting brief clauses or partial design-system ownership in one round when needed.", "required": false}]
hooks: []
conflicts: []
reads: ["design_file", "brand_guidelines"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->

# Design Reasoning (intent model, Sanzo Wada palettes and 9-step brandkit)

Turns raw design words or a product pigment into measured parameters, tested Sanzo Wada screen palettes, a 9-step numerical reasoning ledger and a WASM-audited brandkit specimen before UI or website code is written. `<UP>` below stands for `<package_root>/scripts/unparalleled/.agents/skills/unparalleled` and `<UW>` for `<package_root>/scripts/unparalleled/.agents/skills/unparalleled-website`.

## Behavior

`<UP>/SKILL.source.md`, `<UP>/commands/{intent,brief,palette,brandkit}.md` and `<UP>/references/{prompt-architect,existing-design-system,palette-library,design-reasoning}.md` are the full version of this method. Open only the file and section the active intent needs; where this body and an original differ, the original wins, except for the changes listed under Sources. Keep working directory at the **project root**.

0. **Scope by the selected intent.**
   - `unparalleled.intent`: run step 1 (and write `prompt-handoff.md` when grounding a brief per `commands/brief.md`), record `design_reasoning_kit` as `{"mode": "not-requested"}` and stop.
   - `unparalleled.wada-palette`: run step 1 (`intent.mjs` for colour axes and `excluded_terms`) and step 2, record `design_reasoning_kit` with the adapted role palette and measured contrast pairs, and stop.
   - `unparalleled.reasoning-kit`: run steps 1 through 4 end to end.
1. **Read design intent and existing system** (`<UP>/commands/intent.md`, `<UP>/commands/brief.md`, `<UP>/references/prompt-architect.md`, `<UP>/references/existing-design-system.md`).
   - Run `node "<UP>/scripts/intent.mjs" "<brief>" [--kind website|ui] --json` to compute the 11 design axes (`lightness`, `chroma`, `temperature`, `contrast`, `hue_spread`, `energy`, `formality`, `density`, `expressiveness`, `technicality`, `era`), driving clauses, `cliche_warnings`, vocabulary terms, starting typography/spacing/motion parameters and expressive Google Fonts candidates.
   - In an existing codebase, also run `node "<UP>/scripts/detect-design-system.mjs" . --json` (and respect any confirmed project `DESIGN.md` from `recorded_outputs` or disk). Verdict `established` makes downstream work **system-bound** (tokens, type scale, spacing and components locked); verdict `partial` asks once whether to keep or replace.
   - Report the reading in the user's terms (axes moved, excluded/unreadable terms, cliché traps to beat); when grounding a brief (`commands/brief.md`), save the handoff under `.unparalleled/prompt-handoff.md` (or the user-named path) preserving all explicit user choices.
2. **Build and certify a Sanzo Wada or role-mapped palette** (`<UP>/commands/palette.md`, `<UP>/references/palette-library.md`, `<UW>/references/intelligence/color.md`).
   - When a product supplies a pigment (logo, photo, material hex), run `node "<UP>/scripts/palette-library.mjs" for <hex>` (`near <hex>`, `show <n>`, `name <hex>`, or `browse --theme light|dark --vividness ... --seed ...`) against Sanzo Wada's 348 combinations (1933–34) and xkcd names, then `node "<UP>/scripts/palette-library.mjs" adapt <number> --theme light|dark --json` to map one combination onto dominant ground (~60–70%), support (~20–30%), sharp accent (~5–10%), derived readable text and `accent-ui` roles.
   - If an external `color-intelligence` CLI is available on `PATH`, you may also certify or generate role palettes via `color-intelligence generate` / `analyze_palette`; otherwise complete the source's packaged Node route: measure every real foreground/background pair (4.5:1 normal text, 3:1 large text and UI graphics, including hover/focus/disabled/selected) with `node "<UW>/scripts/check-contrast.mjs" --pairs <pairs.json>` and inspect spread with `node "<UW>/scripts/score-palette.mjs" --input <palette.json>`. Credit Sanzo Wada and *A Dictionary of Color Combinations* (for example *"Wada combination 214, adapted"*) whenever a Wada combination is published (`<UP>/engine/palettes/SOURCES.md`).
3. **Walk the 9-step numerical reasoning ledger** (`<UP>/commands/brandkit.md`, `<UP>/references/design-reasoning.md`).
   - Write `.unparalleled/design-reasoning.md` (or `<out-dir>/design-reasoning.md`) across all 9 ordered sections (`1. Intent`, `2. Color`, `3. Contrast`, `4. Brightness and depth`, `5. Typography scale`, `6. Rhythm`, `7. Negative space`, `8. Motion`, `9. Voice and words`), each containing `Engine:`, `Decision:` (concrete numbers or rules, never bare adjectives like *clean*, *modern*, *premium*), `Because:` (citing a product fact, user quote, brand asset or inherited system path) and `Check:`.
   - Validate with `node "<UP>/scripts/ledger-check.mjs" <ledger-path>` until it exits `0`.
4. **Emit and audit the brandkit and specimen** (`<UP>/commands/brandkit.md`).
   - For a full specimen pass the adapted Wada JSON (including its source, theme and role list) or a measured role map of opaque sRGB hex values. Keep accent-ui for controls and focus. Re-measure text on the actual fill, including any substitutions. Verify computed colors on the specimen in a browser or report that check as unverified. Only a supplied certificate supports a certification claim.
   - When **not** system-bound, run `node "<package_root>/capabilities/tools/build-kit.mjs" "<brief>" --name "<product>" --ledger <ledger-path> --colors <colors.json> --fonts "<Display>,<Body>" [--set <key=value>...] --out-dir <brand-dir>` (default `.unparalleled/brand` unless the user specifies an output folder) to write `brandkit.json` and `tokens.css`, build a one-page `specimen.html` using only `tokens.css` (showing every type-scale step, colour role pairs, spacing rhythm, motion + reduced-motion sample, name, headline, value statement and CTA), and verify with `node "<package_root>/capabilities/tools/check-design.mjs" --css <brand-dir>/tokens.css --html <brand-dir>/specimen.html --expect <brand-dir>/brandkit.json`.
   - Never overwrite root `DESIGN.md` (`design-file` owns it), `docs/brand-guidelines.md` (`brand-identity` owns it), or existing project `:root` / Tailwind `@theme` files unasked. Record `intent_read` and `design_reasoning_kit`.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. Return both required output keys as JSON strings. For a mapped step, submit them through the coordinator's `step` or `record` command with the step's `map_id` and `capability`. Read earlier outputs from `recorded_outputs` or `<state_dir>/map.md` only. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `intent_read` `{"axes": {}, "cliche_warnings": [], "fonts": {}, "existing_system": "established|partial|none"}`, `design_reasoning_kit` `{"mode": "not-requested|palette|brandkit|system-bound", "wada_combination": null, "ledger_path": "...|null", "brandkit_path": "...|null", "tokens_path": "...|null", "specimen_path": "...|null", "pairs_verified": true}`.

## Specifics

- **Offline determinism.** `intent.mjs` (quantized `potion-base-8M` student model), `palette-library.mjs` (Sanzo Wada + xkcd), `detect-design-system.mjs`, `ledger-check.mjs`, `brandkit.mjs` and `audit.mjs` (`unparalleled_audit.wasm`) run offline on Node.js 20+ with zero npm install and zero network requests.
- **Coexistence with `DESIGN.md` and `docs/brand-guidelines.md`.** Artifacts produced here (`brandkit.json`, `tokens.css`, `design-reasoning.md`) live under `.unparalleled/` or the user-requested folder as candidate/working specifications; `design-file` and `brand-identity` read `intent_read` and `design_reasoning_kit` as `proposed` source data when persisting project-wide contracts.

## Checks

- **intent_engine_and_system_checked**: `intent.mjs` ran on the brief (and `detect-design-system.mjs` ran when working in a codebase), reporting axes, driving words, cliché warnings and system-bound status without presenting parameters as quality scores.
- **wada_or_roles_measured**: every colour role traces to a product pigment, Wada combination (credited per `SOURCES.md`), brand commitment or stated trait, and every foreground/background pair meets its WCAG contrast floor as measured by `palette-library.mjs adapt`, `check-contrast.mjs` or `color-intelligence`.
- **ledger_nine_steps_numeric**: `design-reasoning.md` covers all 9 steps in order with numeric/rule decisions and factual `Because` lines, and `ledger-check.mjs` exited `0`.
- **brandkit_and_specimen_audited**: `build-kit.mjs` validated the roles and ledger, `brandkit.mjs` emitted `brandkit.json` and `tokens.css`, `specimen.html` was built on `tokens.css`, and `audit.mjs --expect` passed with zero blockers.
- **project_design_owners_protected**: root `DESIGN.md`, `docs/brand-guidelines.md` and existing unmanaged project token files were not overwritten.

## Sources

- AI intent mapping: `unparalleled` (`.agents/skills/unparalleled/SKILL.md`) → `unparalleled.intent` (`commands/intent.md`, `commands/brief.md`, `scripts/intent.mjs`, `scripts/detect-design-system.mjs`, `references/prompt-architect.md`), `unparalleled.wada-palette` (`commands/palette.md`, `scripts/palette-library.mjs`, `references/palette-library.md`, `engine/palettes/{index.mjs,wada.json,xkcd.json,SOURCES.md}`, discipline `scripts/{check-contrast,score-palette}.mjs`), and `unparalleled.reasoning-kit` (`commands/brandkit.md`, `scripts/ledger-check.mjs`, `scripts/brandkit.mjs`, `references/design-reasoning.md`, `templates/design-reasoning.template.md`).
- Source: unparalleled (`Phantom-Con-Artist/unparalleled-skillset@48caf5d8`, commit `48caf5d8e6766fb1799e4c2dca9cd0c50a671840`, pin `static`, MIT, Copyright (c) 2026 Subhradeep Sarkar; third-party palette notices in `.agents/skills/unparalleled/engine/palettes/SOURCES.md`: Matt DesLauriers / Dain M. Blodorn Kim Sanzo Wada dataset MIT, Randall Munroe xkcd colour survey CC0 1.0; quantized `intent-1` weights in `engine/intent/model/` distilled from MIT `minishlab/potion-base-8M`, MIT `BAAI/bge-base-en-v1.5` and MIT `CyberAgentAILab/text2palette`). Packaged under `<package_root>/scripts/unparalleled/.agents/skills/`.
- Changes for coexistence (ADR-0017):
  - The Wada engine returns role objects while brandkit.mjs takes a keyed color map. Use the MUIUX build-kit.mjs adapter for complete specimens. Keep the upstream ledger and WASM engines and reject empty or mismatched colors in check-design.mjs.
  - `/unparalleled <command>` router dispatch in `SKILL.md` is replaced by coordinator intent classification; `/unparalleled intent` stays available as the typed shortcut `muiux-intent`.
  - Bundling `packages/color-intelligence/**` is omitted because its nested `LICENSE` alters Section 8 of Apache-2.0 (`consequential` → `exemplary damages`, failing ADR-0005 INV-001); step 2 uses the source's own packaged Node color route (`palette-library.mjs`, `check-contrast.mjs`, `score-palette.mjs`) or an externally installed `color-intelligence` CLI on `PATH` (`references/intelligence/color.md` routes `cli` and `fallback`), without registering `color-intelligence` as a session-wide MCP server.
  - Working files default to `.unparalleled/` so root `DESIGN.md` (`design-file`) and `docs/brand-guidelines.md` (`brand-identity`) keep single writers.
  - Optional Claude Code `UserPromptSubmit` hook (`lib/hook.js` / `structure-prompt.mjs`) is dropped so unrelated sessions pay zero per-turn hook cost.
- Runtime dependencies: Node.js 20+ (bundled engines use Node standard library + WebAssembly only); optional `color-intelligence` CLI on `PATH`. No API keys. Hooks: none adopted (`lib/hook.js` dropped at intake).
- Relations:
  - `bespoke-website`, `bespoke-app-ui`, `deterministic-design-audit` (same source, downstream): consume `intent_read` and `design_reasoning_kit` via `reads`.
  - `aesthetic-direction` (beside / complementary): `aesthetic-direction` proposes 4 interactive visual directions for an unbranded HTML prototype without running embeddings or a 9-step ledger, and can read `intent_read` as input evidence.
  - `color-critique` (beside): `color-critique` measures and diagnoses an existing visual/palette with Python OKLCH boards without generating role tokens; `unparalleled.wada-palette` constructs a role-mapped screen palette from a pigment via Sanzo Wada's 348 combinations.
  - `design-file` and `brand-identity` (complementary, downstream): both `reads` `design_reasoning_kit` (and `design-file` also `reads` `intent_read`) as `proposed` source data to persist `DESIGN.md` or `docs/brand-guidelines.md`.
  - Evidence: `.agents/skills/unparalleled/{SKILL.md,commands/*.md,references/*.md,scripts/*.mjs,engine/**}` at `48caf5d8`, harmonized on 2026-12-11.
