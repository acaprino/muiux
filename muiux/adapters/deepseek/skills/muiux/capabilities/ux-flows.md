---
id: ux-flows
role: ux-flow-architecture
resumable: true
when: "—"
after: []
outputs: ["use_cases", "screen_map", "flow_diagrams", "ux_wireframes", "ux_handoff"]
checks: ["use_cases_approved", "diagrams_complete_and_bounded", "wireframes_linked_no_dead_ends", "handoff_and_preview_delivered"]
intents: [{"id": "ui.ux-flows", "description": "Design end-to-end app user flows: use cases, screen maps, Mermaid flowchart/state/sequence diagrams, linked clickable lo-fi HTML flow wireframes, and a UX handoff doc (with optional Figma export only when requested).", "excludes": ["Exploring two or three competing low-fidelity layout variations of one screen or flow in a single file belongs to wireframe.", "Building a hi-fi interactive clickable prototype with visual styling belongs to ui-prototype.", "Applying or reviewing the twenty laws of UX or practical design tips on a screen's code belongs to ux-laws or design-tips.", "Choosing visual styles, colours, typography or writing DESIGN.md belongs to visual-direction, aesthetic-direction, design-guidance or design-file."]}]
tools: [{"name":"file-access","purpose":"Read an existing PRD (such as docs/product/prd.md) or user feature descriptions, read the packaged Mermaid patterns and wireframe template, and write docs/ux-flows/ artifacts.","required":true},{"name":"browser","purpose":"Open the entry wireframe in a browser or Chrome DevTools MCP for interactive preview when available.","required":false},{"name":"shell","purpose":"Open the entry wireframe locally when browser automation is unavailable.","required":false},{"name":"design-canvas","purpose":"Optional Figma desktop Dev Mode MCP Server (Code to Canvas) only when the user explicitly requests exporting wireframes to Figma and confirms the prerequisites.","required":false}]
hooks: []
conflicts: []
reads: ["brand_guidelines"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->

# UX Flows (end-to-end user flows, diagrams and clickable flow wireframes)

Bridges product requirements and visual design by producing structured use cases, Mermaid architecture diagrams (screen map, flowchart, state diagram, sequence diagram), linked multi-screen lo-fi HTML wireframes and a consolidated handoff document under `docs/ux-flows/`. `<UF>` below stands for `<package_root>/scripts/ux-flow-designer`. The method is `<UF>/SKILL.source.md`; Mermaid conventions are in `<UF>/references/mermaid-patterns.md`, the wireframe base is `<UF>/assets/wireframe-template.html`, and optional Figma Code-to-Canvas export steps are in `<UF>/references/figma-integration.md`. Each original is the full version and wins where this body differs, except for the changes listed in the Sources section.

## Behavior

Execute all four phases in order; do not skip Phase 3 once Phase 2 runs.

1. **Phase 1 — Use Case Extraction** (`### Phase 1 — Use Case Extraction` in `<UF>/SKILL.source.md`). Read `docs/product/prd.md` if present; otherwise gather the feature list or use cases directly from the user. Document each use case (`UC-001`, `UC-002`, ...) with ID, Name, Actors, Preconditions, Main Flow, Alternative Flows (branches, error paths, edge cases) and Postconditions, and save to `docs/ux-flows/use-cases.md`. Present the use case list to the user and wait for explicit approval before starting Phase 2.
2. **Phase 2 — Mermaid Diagrams** (`### Phase 2 — Mermaid Diagrams`). Open `<UF>/references/mermaid-patterns.md` for syntax patterns and consistent `classDef` styling.
   - Generate the master screen map at `docs/ux-flows/diagrams/screen-map.md`.
   - For each approved use case, generate three bounded diagrams (max 15–20 nodes each; split complex flows into sub-flows): `flow.md` (`graph TD`), `states.md` (`stateDiagram-v2`) and `sequence.md` (`sequenceDiagram` with frontend-backend HTTP methods) under `docs/ux-flows/diagrams/{use-case-id}/`.
   - Write the index at `docs/ux-flows/diagrams/INDEX.md`.
3. **Phase 3 — Linked HTML Flow Wireframes** (`### Phase 3 — HTML Wireframes (Clickable Prototype)`). Once Phase 2 completes, proceed directly to Phase 3 without pausing to ask whether to skip it.
   - Base each unique screen on `<UF>/assets/wireframe-template.html`: self-contained inline CSS, 375px mobile-first viewport, grayscale wireframe aesthetic (`#f5f5f5`, dashed `#ccc`, `#666` placeholders), template `.wf-*` classes and footer metadata naming screen and use case IDs.
   - Wire pure HTML `<a href="target.html" class="wf-link">` navigation across buttons, tab bars, back links, list items and cards with **zero JavaScript** and **no dead ends** (every screen has at least one outgoing link).
   - Save all screens under `docs/ux-flows/wireframes/` and generate `docs/ux-flows/wireframes/INDEX.md`.
   - Proactively offer browser preview of the entry screen via available browser tooling or local open command.
4. **Phase 4 — Consolidation and Handoff** (`### Phase 4 — Consolidation and Handoff`). Generate `docs/ux-flows/UX-FLOWS.md` with Master Screen Map, Screen Inventory, Use Case Diagrams, Clickable Prototype Links, Navigation Patterns and Open Questions for downstream visual design (`design-guidance`, `visual-direction`, `aesthetic-direction`, `ui-prototype` or `design-file`). Inform the user that optional Figma Code-to-Canvas export is available if requested.
5. **Optional Figma Export** (`## Figma Export (Optional)`). Never probe Figma MCP automatically. Only when the user explicitly asks to export wireframes to Figma: state the prerequisites first (Figma desktop app with Dev Mode MCP Server enabled, MCP endpoint `http://127.0.0.1:3845/sse`, browser preview tool), wait for explicit confirmation, and only then open `<UF>/references/figma-integration.md`.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. Return `use_cases` (path and approved UC count), `screen_map` (path and screen list), `flow_diagrams` (index path and per-UC diagram paths), `ux_wireframes` (index path, screen HTML paths and preview status) and `ux_handoff` (`docs/ux-flows/UX-FLOWS.md` path and open questions) as JSON strings. For a mapped step, submit them through the coordinator's `record` command with the step's `map_id` and `capability`. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `use_cases` `{"count": 0, "path": "..."}`, `screen_map` `{"screens": []}`, `flow_diagrams` `{"diagrams": []}`, `ux_wireframes` `{"paths": []}`, `ux_handoff` `{"path": "..."}`.

## Specifics

- **Resumable across approval:** Phase 1 stops for explicit user approval of use cases before Phase 2 runs, so this step uses a resumable map even alone.
- **No competing installs:** Do not check `~/.claude/skills/ui-ux-pro-max/` or `~/.claude/skills/product-manager-toolkit/` and do not propose installing external skill packs; MUIUX already provides `design-guidance` and `canvas-design`.
- **Distinct from `wireframe` and `ui-prototype`:** This step designs multi-screen app UX architecture (use cases, screen maps, state/sequence/flow diagrams, linked lo-fi screen inventory). Exploring 2–3 competing lo-fi layouts of one screen stays in `wireframe`; building a hi-fi interactive prototype stays in `ui-prototype`.

## Checks

- **use_cases_approved**: `docs/ux-flows/use-cases.md` documents ID, Name, Actors, Preconditions, Main Flow, Alternative Flows and Postconditions for every use case and received explicit user approval before Phase 2 ran.
- **diagrams_complete_and_bounded**: `screen-map.md`, `INDEX.md` and all three diagrams (`flow.md`, `states.md`, `sequence.md`) exist per approved use case, each bounded to 15–20 nodes with `classDef` styling.
- **wireframes_linked_no_dead_ends**: every unique screen has a self-contained pure-HTML 375px wireframe (no JS) under `docs/ux-flows/wireframes/`, listed in `INDEX.md`, with at least one outgoing link and consistent shared tab bars.
- **handoff_and_preview_delivered**: `docs/ux-flows/UX-FLOWS.md` consolidates maps, inventory, links, patterns and open questions, browser preview was offered, and Figma export was only entered on explicit request after prerequisite confirmation.

## Sources

- AI intent mapping: ux-flow-designer → ui.ux-flows, covering all four mandatory phases (use cases, Mermaid flow/state/sequence diagrams, linked multi-screen HTML wireframes, master handoff) plus explicit-request Figma Code-to-Canvas export.
- Source: ux-flow-designer (thomaspraun/ux-flow-designer@4d2052b3, MIT, Copyright (c) 2026 Thomas Praun; commit `4d2052b3cb69884758a8f1f823ed9ecbb571c60a`, pin `static` since 2026-12-04, `head` before: the upstream publishes no release or tag) — `SKILL.md`, `references/mermaid-patterns.md`, `references/figma-integration.md` and `assets/wireframe-template.html`, packaged under `<package_root>/scripts/ux-flow-designer/` (`SKILL.md` as `SKILL.source.md`).
- Changes for coexistence (ADR-0017):
  - Frontmatter `name` and `description` are not activation rules: the coordinator classifies by meaning.
  - The upstream prerequisite checks for `~/.claude/skills/ui-ux-pro-max/` and `~/.claude/skills/product-manager-toolkit/` and `references/install-commands.md` are not followed (read at intake only, dropped in `delivery.json`): MUIUX already provides `design-guidance` and `canvas-design`, and a capability never installs external skill packs.
  - Outputs and approval state hand off through `## Output handoff` and the coordinator's resumable map.
- Not carried: `README.md` (repository presentation) and `references/install-commands.md` (intake-only; competing skill installation commands).
- Runtime dependency: none required (browser/DevTools MCP and Figma desktop Dev Mode MCP are optional host capabilities). Hooks: none.
- Harmonized by: prompts/harmonizer.md (2026-11-30) — fills the UX architecture and end-to-end flow gap beside `ux-laws` (evaluates/fixes a screen or flow against 20 UX laws), `wireframe` (2–3 lo-fi layout directions of a screen in one file) and `ui-prototype` (hi-fi clickable prototype).
- Relations:
  - `ux-laws` (complementary, downstream): applies or reviews 20 UX laws against the designed flows or built screens.
  - `wireframe` (beside): competing lo-fi layout directions of one screen vs multi-screen flow architecture here.
  - `ui-prototype`, `canvas-design`, `design-guidance`, `design-file` (downstream): consume `ux_handoff` and `screen_map` for visual design, prototyping or canvas work.
  - `brand-identity` (optional upstream): `reads` `brand_guidelines` when a brand exists.
  - Evidence: `thomaspraun/ux-flow-designer@4d2052b3` (`SKILL.md`, `references/mermaid-patterns.md`, `references/figma-integration.md`, `assets/wireframe-template.html`, `references/install-commands.md`), harmonized on 2026-11-30.
