---
id: brand-identity
role: brand-identity
when: "—"
after: []
outputs: ["brand_guidelines", "brand_tokens", "brand_audit"]
checks: ["brand_guidelines_grounded", "existing_tokens_protected", "brand_checks_evidenced"]
intent_checks: {"ui.brand-guidelines": ["brand_guidelines_grounded", "existing_tokens_protected"], "ui.brand-audit": ["brand_checks_evidenced"]}
check_conditions: {"existing_tokens_protected": "sync-brand-to-tokens.cjs was run or token files were written in this step."}
intents: [{"id": "ui.brand-guidelines", "description": "Define or update brand voice, tone, messaging, logo rules, brand colors/typography, and asset standards (docs/brand-guidelines.md), optionally syncing managed brand tokens (assets/design-tokens.json/css) or brand JSON.", "excludes": ["Authoring or updating an engineering DESIGN.md specification belongs to design-file (this step never rewrites DESIGN.md).", "Designing social, ad or campaign banners belongs to banner-design.", "Auditing existing marketing assets, copy tone or image colors against brand guidelines without rewriting guidelines is ui.brand-audit.", "Choosing a no-brand app visual direction or building a landing page belongs to aesthetic-direction or visual-direction."]}, {"id": "ui.brand-audit", "description": "Audit branded copy, marketing assets, file naming/sizes or image colors against existing brand guidelines and approval/consistency checklists using the packaged Node.js verification scripts without rewriting brand guidelines.", "excludes": ["Creating or editing docs/brand-guidelines.md or syncing token files is ui.brand-guidelines.", "Measuring general visual/UI color harmony with OKLCH previews belongs to color-critique.", "Auditing HTML UI accessibility or craft belongs to design-review or interface-polish."]}]
tools: [{"name":"file-access","purpose":"Read and write docs/brand-guidelines.md, inspect existing CSS/Tailwind token sources, and open packaged brand references and templates.","required":true},{"name":"shell","purpose":"Run the packaged Node.js brand helper scripts (inject-brand-context.cjs, sync-brand-to-tokens.cjs, validate-asset.cjs, extract-colors.cjs) from the project root.","required":false}]
hooks: []
conflicts: []
reads: ["design_file", "palette", "typography"]
---
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->

# Brand Identity (voice, messaging, visual guidelines and brand compliance)

Defines, maintains and audits brand voice, messaging frameworks, logo and visual identity guidelines (`docs/brand-guidelines.md`), asset organization standards and managed brand token sync. `<BR>` below stands for `<package_root>/scripts/ui-ux-pro-max/.claude/skills/brand`. The full method is `<BR>/SKILL.source.md`; open only the reference files under `<BR>/references/` or the starter `<BR>/templates/brand-guidelines-starter.md` that the task needs. Each original wins where this body differs, except for the changes listed in the Sources section.

## Behavior

Keep the shell working directory at the **project root** when invoking scripts, passing the full packaged script path (`node "<BR>/scripts/<script>.cjs" ...`) so scripts read/write project files (`docs/brand-guidelines.md`, `assets/design-tokens.*`) relative to the project root.

1. **Create or define brand guidelines** (`ui.brand-guidelines`). Start from `<BR>/templates/brand-guidelines-starter.md` and `<BR>/references/brand-guideline-template.md`. Open the specific domain references needed:
   - Voice and tone: `<BR>/references/voice-framework.md`
   - Messaging pillars and positioning: `<BR>/references/messaging-framework.md`
   - Visual identity, colors, typography and logo rules: `<BR>/references/visual-identity.md`, `<BR>/references/color-palette-management.md`, `<BR>/references/typography-specifications.md`, `<BR>/references/logo-usage-rules.md`
   - Asset naming and folders: `<BR>/references/asset-organization.md`
   Never invent unconfirmed brand rules or overwrite a confirmed project `DESIGN.md` (`design-file` owns `DESIGN.md`).
2. **Update brand guidelines & sync tokens** (`ui.brand-guidelines`, `<BR>/references/update.md`). Gather confirmed updates (theme, primary/secondary/accent names and hexes, brand mood), update `docs/brand-guidelines.md`, and run `node "<BR>/scripts/sync-brand-to-tokens.cjs"` only when token sync is requested or part of an explicit brand update.
   - **Token safety guard:** `sync-brand-to-tokens.cjs` stops if it detects existing `:root` custom properties, Tailwind v4 `@theme` variables, or Tailwind theme configs. Inspect the reported files first; never create a parallel token system beside them, and pass `--force` **only** when the user explicitly confirms replacing previously managed `assets/design-tokens.*` outputs.
   - Verify synced context with `node "<BR>/scripts/inject-brand-context.cjs" --json`.
3. **Audit brand consistency, assets or colors** (`ui.brand-audit`). Change no guideline files.
   - Copy/brand compliance review: apply `<BR>/references/consistency-checklist.md` and `<BR>/references/approval-checklist.md`.
   - Asset naming, size and format validation: run `node "<BR>/scripts/validate-asset.cjs" <asset-path> --json` (never run `--fix` during a report-only audit).
   - Palette extraction / comparison against `docs/brand-guidelines.md`: run `node "<BR>/scripts/extract-colors.cjs" --palette` or `node "<BR>/scripts/extract-colors.cjs" <image-path>`.
   - Context extraction for downstream prompts: run `node "<BR>/scripts/inject-brand-context.cjs" --json`.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. Return `brand_guidelines` (path and summary of voice/messaging/visual rules, or `none` if audit-only), `brand_tokens` (synced token file paths or `none`) and `brand_audit` (consistency/asset/color findings, or `none` if create/update-only) as JSON strings. For a mapped step, submit them through the coordinator's `record` command with the step's `map_id` and `capability`. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `brand_guidelines` `{"path": "docs/brand-guidelines.md", "updated": true}`, `brand_tokens` `{"paths": ["..."]}`, `brand_audit` `{"findings": [], "verdict": "..."}`.

## Specifics

- **Offline Node.js scripts:** all four scripts (`inject-brand-context.cjs`, `sync-brand-to-tokens.cjs`, `validate-asset.cjs`, `extract-colors.cjs`) plus the packaged helper `<package_root>/scripts/ui-ux-pro-max/.claude/skills/design-system/scripts/generate-tokens.cjs` use Node.js built-ins only (`fs`, `path`, `child_process` for invoking the local `generate-tokens.cjs`) and send no data off the machine.
- **Beside `design-file`:** `docs/brand-guidelines.md` owns brand voice, messaging, logo rules and marketing asset governance; `DESIGN.md` owns engineering UI specification and code-check enforcement (`design-file`). Where a confirmed `DESIGN.md` already fixes UI tokens, align with it or flag differences instead of rewriting `DESIGN.md`.

## Checks

- **brand_guidelines_grounded**: every voice, messaging, logo, color and typography rule in `docs/brand-guidelines.md` traces to user input, existing verified brand files or confirmed design tokens, with no fabricated brand rules.
- **existing_tokens_protected**: existing `:root`, Tailwind `@theme` or project token files were checked before syncing, `--force` was used only with explicit user approval on managed `assets/design-tokens.*`, and no `DESIGN.md` was rewritten. Not applicable when no token sync ran.
- **brand_checks_evidenced**: every audit finding cites the checklist rule, file/asset inspected or actual helper script output, and no guideline file was modified.

## Sources

- AI intent mapping: brand → ui.brand-guidelines (create/update guidelines, references, starter template, `sync-brand-to-tokens.cjs` and `inject-brand-context.cjs`) and ui.brand-audit (consistency/approval checklists, `validate-asset.cjs` and `extract-colors.cjs`).
- Source: ui-ux-pro-max (nextlevelbuilder/ui-ux-pro-max-skill@6bebbb93, static since 2026-12-04, head before, MIT, Copyright (c) 2024 Next Level Builder; skill metadata credits `claudekit`) — `.claude/skills/brand/SKILL.md`, `references/**`, `scripts/{extract-colors,inject-brand-context,sync-brand-to-tokens,validate-asset}.cjs`, `templates/brand-guidelines-starter.md`, plus `.claude/skills/design-system/scripts/generate-tokens.cjs` (called by `sync-brand-to-tokens.cjs`), packaged under `<package_root>/scripts/ui-ux-pro-max/.claude/skills/` (`SKILL.md` as `SKILL.source.md`).
- Upstream comparison, 2026-12-04 (eceaaca4 to 6bebbb93). This capability's files and the license are byte-identical.
- Changes for coexistence (ADR-0017):
  - Frontmatter `name`, `description`, `argument-hint` and `## Routing` (`$ARGUMENTS` / `/brand update` slash syntax) are not carried as activation: the coordinator classifies by meaning.
  - Script invocations resolve via `<package_root>/scripts/ui-ux-pro-max/.claude/skills/brand/scripts/` while keeping working directory at the project root.
  - Boundary with `design-file`: this capability never rewrites `DESIGN.md` and respects `sync-brand-to-tokens.cjs`'s guard against overwriting non-managed project token files.
  - `inject-brand-context.cjs` is an on-demand helper output, never a session-wide hook or prompt injector.
- Not carried: `.claude/skills/brand/scripts/tests/**` (upstream tests) and the sibling `design-system` skill as a whole (only its 5 KB `generate-tokens.cjs` helper travels for `sync-brand-to-tokens.cjs`).
- Runtime dependency: Node.js 18+ (standard library only) when running the optional `.cjs` helper scripts. Hooks: none.
- Harmonized by: prompts/harmonizer.md (2026-11-30) — owns brand voice, messaging, logo rules, marketing asset validation and `docs/brand-guidelines.md`; downstream `banner-design` reads `brand_guidelines` and `brand_tokens`.
- Relations:
  - `banner-design` (same source, downstream): reads `brand_guidelines` and `brand_tokens`.
  - `design-file` (beside): `DESIGN.md` owns engineering UI specification and CI token checks; `brand-identity` owns brand voice, messaging, logo governance and marketing assets.
  - `color-critique` (beside): measured OKLCH visual critique vs brand palette compliance here.
  - `ux-flows` (downstream): may read `brand_guidelines`.
  - Evidence: `nextlevelbuilder/ui-ux-pro-max-skill@eceaaca4` (`.claude/skills/brand/**` and `.claude/skills/design-system/scripts/generate-tokens.cjs`), harmonized on 2026-11-30.
