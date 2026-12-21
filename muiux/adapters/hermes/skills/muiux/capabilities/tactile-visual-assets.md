---
id: tactile-visual-assets
role: tactile-visual-assets
when: —
after: []
outputs: ["tactile_direction", "tactile_assets"]
checks: ["format_and_copy_fit", "material_explains_concept", "asset_verified", "motion_and_fallback"]
intent_checks: {"tactile.static": ["format_and_copy_fit", "material_explains_concept", "asset_verified"], "tactile.moving": ["format_and_copy_fit", "material_explains_concept", "asset_verified", "motion_and_fallback"]}
check_conditions: {"asset_verified": "The brief asks for actual artwork, source layers or code rather than ideation or prompts alone.", "motion_and_fallback": "This step produces a moving deliverable. For a downstream WebGPU implementation this step hands off the still, layers and motion brief, and shader-effects checks playback."}
intents: [{"id": "tactile.static", "description": "Conceive or produce tactile still art, text-free heroes, bento sets, transparent PNG cutouts, editorial posters, covers and asset prompts. Translate a product concept into a mechanical, scientific or hybrid metaphor with selective material contrast.", "excludes": ["Moving kits use tactile.moving. Campaign layouts use banner-design. App icons and store graphics have dedicated steps. A generic website request alone does not require artwork."]}, {"id": "tactile.moving", "description": "Create a material animation, video/GIF loop, interactive illustration or tactile kit with stills and layers for live rendering. Includes light SVG, CSS and Canvas delivery.", "excludes": ["Skip for existing shader edits, ordinary UI motion, scroll choreography and generic exports. A premium look alone needs no artwork."]}]
tools: [{"name":"file-access","purpose":"Read project assets and deliver the selected format or component.","required":false},{"name":"image-generation","purpose":"Generate still artwork and isolated assets with actual alpha where requested.","required":false},{"name":"video-generation","purpose":"Render a material loop from the chosen direction or supplied reference when supported.","required":false},{"name":"browser","purpose":"Inspect crops, movement, timing, reduced motion and interaction on target screens.","required":false},{"name":"image-inspection","purpose":"Inspect generated art, text, edges and alpha on contrasting grounds.","required":false}]
hooks: []
conflicts: []
reads: ["design_file", "brand_guidelines", "brand_tokens", "palette", "typography", "layout", "constraints", "offer", "page_outline", "intent_read", "design_reasoning_kit", "motion-spec", "reduced-motion"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Tactile visual assets

## Behavior

Open the relevant steps of `<package_root>/custom-instructions/tactile-visual-assets/SKILL.source.md` in Italian. The original wins except for the coexistence decisions below. The adjacent `references/presets-and-formats.md` unpacks the matrix and prompt templates. Work in the request's language, including Italian or English.

1. Establish the exact artifact, product truth, destination and still or moving mode (step 1). Read current brand, DESIGN.md, layout and copy constraints before choosing an image. Use saved brief and palette proposals only where consistent. Respect the user's existing art direction. A request for ideas ends with the requested directions or prompts. A request for artwork ends with actual files or an explicit production gap.
2. Translate the concept into a concrete mechanism and a selective finish (steps 2–4). Explain what the material reveals. Keep it to 15–35% against matte ground. Combine eras freely, drawing on original settings and motifs. For a kit lock world, light, palette and finish, changing crop, scale and feature metaphor. For competing options vary the underlying world as well. Keep one focus and protect the copy area at narrow widths.
3. Apply step 5 and the format sheet literally for prompt openings and endings. Panoramic hero and bento art leave titles and actions in real HTML. Use real alpha for cutouts. Posters and complete graphics use only authorized text. Check the actual result and correct spurious type, borders or mockups.
4. For motion, use one coherent physical gesture, the existing motion budget and the reduced version. Deliver a self-contained SVG/CSS, Canvas, WebGL or framework component for ordinary web motion. Prefer light filters and transform/opacity. For requested tactile video or GIF, render with an available tool and inspect the seam. If rendering is unavailable, immediately provide the runnable web loop and identify the missing export. A separate general export or motion specification stays with motion-principles.
5. When the work also calls for a Shaders effect, create the unprocessed base, mask or shape, focal anchor, protected area and a usable still. Describe the response to time or input and the quiet state. Leave live rendering to shader-effects. A static poster, simple CSS glint and transparent cutout incur no shader step.

## Output handoff

Submit `tactile_direction` with the concept, world, finish, area, palette, composition, ratios and gesture. Submit `tactile_assets` with actual paths, purpose, dimensions, transparency, crop/anchor, mask coordinates, fallback and evidence or gaps per asset. State the unproduced parts for a concept-only brief. The site or banner uses these same files. In a combined route shader-effects consumes the base once and preserves the still. Do not edit the managed map.

## Checks

- **format_and_copy_fit** — verify aspect, safe area and permitted literal strings for the target. For a prompt, check the exact opening and closing instructions.
- **material_explains_concept** — identify the metaphor and selective area, check consistency within a set and variation across alternatives.
- **asset_verified** — inspect delivered files at intended size, including a cutout on light and dark or a hero at narrow and wide crops. Report unavailable inspection and missing exports accurately.
- **motion_and_fallback** — inspect natural movement and loop seam or interaction, static equivalent and reduced motion. For the web check the 60 fps target on representative hardware and disclose unmeasured performance.

## Sources

- Source: custom-instructions — owner input `custom-instructions/tactile-visual-assets/SKILL.md`, steps 1–5 and Gotchas. The adjacent format reference was reconstructed from this input for the missing companion named in step 1.
- Changes for coexistence (ADR-0017): MUIUX chooses activation. Map the source's named canvas and retriever to tools actually exposed by the host. The owner supplies the tactile brief and kit, Shaders implements its WebGPU pass, and the page or campaign keeps layout and typography. Route dedicated material loops here to preserve the immediate web fallback when video is unavailable. Leave general file exports with motion-principles. No new hook or tool installation.
- Relations: Steps 1–4 read the brand, design file, landing outline and design-reasoning proposals. Step 5 reads recorded motion timing. A requested Shaders realization takes one further step using the kit (`<package_root>/scripts/shaders/SKILL.source.md`, Composing an effect). Bespoke-website, visual-direction, scroll-storytelling and banner-design read existing art on placement. An asset alone needs none of those steps. Each generation or render may use a provider.
