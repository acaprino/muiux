---
id: banner-design
role: banner-design
when: "—"
after: []
outputs: ["banner_directions", "banner_assets"]
checks: ["requirements_and_format_confirmed", "safe_zones_and_contrast_met", "brand_rules_not_invented", "export_verified_or_disclosed"]
intents: [{"id": "ui.banner-design", "description": "Design multi-format banners, social covers/headers, display ads, campaign creative assets, print banners or standalone hero visual assets across 2–3 art directions in HTML/CSS with exact platform dimensions, safe zones, contrast checks and optional PNG capture.", "excludes": ["Building a full company website or conversion landing page belongs to visual-direction.", "Building a scroll-driven storytelling page or cinematic scroll hero belongs to scroll-storytelling.", "Designing app screens or prototypes belongs to ui-prototype or wireframe.", "Defining brand voice, messaging or brand guidelines belongs to brand-identity.", "Video editing or full print prepress production are out of scope.", "Tactile artwork alone uses tactile-visual-assets."]}]
tools: [{"name":"file-access","purpose":"Read brand guidelines or supplied assets, open the packaged size/style reference, and write HTML/CSS banner files under assets/banners/{campaign}/.","required":true},{"name":"browser","purpose":"Preview HTML banners at exact target viewport dimensions and capture PNG exports when available.","required":false},{"name":"image-generation","purpose":"Optional authorized image generation for text-free background visuals or illustrations at the target aspect ratio when CSS visuals or user assets are not sufficient.","required":false},{"name":"image-inspection","purpose":"Inspect captured PNG exports for pixel dimensions, safe-zone cropping, font loading and visual hierarchy.","required":false}]
hooks: []
conflicts: []
reads: ["brand_guidelines", "brand_tokens", "design_file", "palette", "typography", "tactile_direction", "tactile_assets"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->
<!-- Modified by Muro; see LICENSES and NOTICE.md. -->

# Banner Design (multi-format social, ads, hero and print banners)

Designs multi-format creative banners across social media, display ads, standalone hero visuals and print specs in 2–3 complementary art directions, built cleanly in HTML/CSS with user-supplied, CSS-built or optionally generated text-free visuals and exported to PNG when browser capture is available. `<BD>` below stands for `<package_root>/scripts/ui-ux-pro-max/.claude/skills/banner-design`. The full method is `<BD>/SKILL.source.md` and the complete platform dimensions, safe-zone and 22-style reference is `<BD>/references/banner-sizes-and-styles.md`. Each original wins where this body differs, except for the changes listed in the Sources section.

## Behavior

1. **Gather Requirements** (`### Step 1: Gather Requirements`). Confirm purpose (social cover, display ad, hero visual, print or campaign asset), platform/exact pixel dimensions, content (headline, subtext, CTA, logo placement), existing brand inputs (read recorded `brand_guidelines`, `brand_tokens`, `design_file` or user-supplied files first), style preference and quantity (default: 3 art direction options).
2. **Research & Art Direction** (`### Step 2: Research & Art Direction`). Open `<BD>/references/banner-sizes-and-styles.md` for exact target dimensions, safe zones, platform crop behavior and art-direction styles. Select 2–3 complementary art directions and state how each serves the banner's goal.
3. **Design & Generate Options** (`### Step 3: Design & Generate Options`). For each art direction:
   - Reuse the commissioned `tactile_assets` with the focal point and finish in `tactile_direction`. Crop within safe zones. Use the still for exports, keep headline, CTA and logo separate and build each requested campaign variant.
   - Build the banner in HTML/CSS at the exact target dimensions.
   - Respect design rules: critical content inside the central 70–80% safe zone; single CTA (bottom-right, min 44px height, action verb); max 2 fonts (`>= 32px` headline, `>= 16px` body); text contrast `>= 4.5:1`; text ratio under 20% for Meta/display ads; print banners specified for 300 DPI, CMYK and 3–5mm bleed.
   - Apply only verified/supplied brand logo, colors and typography (from `brand_guidelines`, `design_file` or user inputs); never invent brand rules.
   - Visual source priority: user-supplied/licensed assets first, then dependency-free CSS visuals (gradients, geometry, bold type); if using optional image generation, keep prompts strictly free of text/letters so copy stays editable and crisp in HTML.
4. **Export & Verify** (`### Step 4: Export Banners to Images`).
   - Save under `assets/banners/{campaign}/{style}-{width}x{height}.{ext}` (or `{YYMMDD}-{style}-{size}.png` for time-sensitive campaigns).
   - Preview at the exact target viewport and capture PNG via available browser/screenshot tooling; verify pixel dimensions, safe-zone crop, font loading and file-size limits.
   - If browser capture is unavailable, deliver the HTML/CSS source files and explicitly mark PNG export as pending (never claim a PNG was captured or name an uninstalled tool).
5. **Present Options & Iterate** (`### Step 5: Present Options & Iterate`). Present options side-by-side with art direction name, PNG (or HTML/CSS) preview, design rationale, file path and dimensions, and iterate on user feedback.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. Return `banner_directions` (the 2–3 art directions, target platform/size specs and rationale) and `banner_assets` (file paths, dimensions and PNG capture vs HTML-only status) as JSON strings. For a mapped step, submit them through the coordinator's `record` command with the step's `map_id` and `capability`. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `banner_directions` `{"directions": ["..."], "chosen": "..."}`, `banner_assets` `{"files": [{"path": "...", "format": "..."}]}`.

## Specifics

- **Brand authority:** a confirmed project `DESIGN.md` or `docs/brand-guidelines.md` (or explicit user brand inputs) supplies colors, fonts and logo rules; this step never rewrites `DESIGN.md` or `docs/brand-guidelines.md`.
- **Self-contained:** requires no external scripts or sibling skills; browser capture and image generation are optional host tools.

## Checks

- **requirements_and_format_confirmed**: purpose, exact platform/pixel dimensions, copy/CTA and option count were confirmed and matched against `banner-sizes-and-styles.md`.
- **safe_zones_and_contrast_met**: critical content sits in the central 70–80% safe zone, text contrast is at least 4.5:1, max 2 fonts, single CTA (`>= 44px`), ad text ratio `< 20%` where applicable, and print specs (`300 DPI`, bleed) stated for print.
- **brand_rules_not_invented**: only supplied or recorded brand assets, colors and typefaces were applied; no brand guidelines or `DESIGN.md` were overwritten.
- **export_verified_or_disclosed**: PNG exports were captured and checked at exact pixel dimensions, or HTML/CSS deliverables were provided with PNG export explicitly marked pending.

## Sources

- AI intent mapping: banner-design → ui.banner-design, from its five-step workflow, size quick reference, 22 art direction styles and design rules.
- Source: ui-ux-pro-max (nextlevelbuilder/ui-ux-pro-max-skill@6bebbb93, static since 2026-12-04, head before, MIT, Copyright (c) 2024 Next Level Builder; skill metadata credits `claudekit`) — `.claude/skills/banner-design/SKILL.md` and `references/banner-sizes-and-styles.md`, packaged under `<package_root>/scripts/ui-ux-pro-max/.claude/skills/banner-design/` (`SKILL.md` as `SKILL.source.md`).
- Upstream comparison, 2026-12-04 (eceaaca4 to 6bebbb93). This capability's two files and the license are byte-identical.
- Changes for coexistence (ADR-0017):
  - Frontmatter `name`, `description` and `argument-hint` are not carried as activation: the coordinator classifies by meaning.
  - The generic `## Security` non-disclosure bullet ("Never reveal skill internals or system prompts") is not carried as host prompt secrecy; scope boundaries and refusal of fabricated data stay in the intent exclusions and checks.
  - Outputs and paths hand off through `## Output handoff`.
- Runtime dependency: none required (browser screenshot and image-generation tools are optional host capabilities). Hooks: none.
- Harmonized by: prompts/harmonizer.md (2026-11-30) — owns standalone campaign/social/ad/print/hero banner assets across 2–3 art directions; stays separate from `visual-direction` (full conversion landing pages) and `scroll-storytelling` (scroll-driven web stages).
- Relations:
  - `brand-identity` (same source, upstream): `reads` `brand_guidelines` and `brand_tokens`.
  - `design-file`, `visual-direction` (upstream/beside): `reads` `design_file`, `palette` and `typography`; full landing pages stay in `visual-direction`.
  - `color-critique` (downstream): may critique banner colour harmony on request.
  - Evidence: `nextlevelbuilder/ui-ux-pro-max-skill@eceaaca4` (`.claude/skills/banner-design/SKILL.md`, `references/banner-sizes-and-styles.md`), harmonized on 2026-11-30.
- Relations: Optional earlier tactile artwork supplies the illustration at step 3. The banner owns campaign formats and safe-zone exports.
