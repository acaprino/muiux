---
id: shader-effects
role: shader-effects
when: —
after: []
outputs: ["shader_effect"]
checks: ["effect_scoped", "layers_and_props_verified", "fallback_usable", "render_and_budget"]
check_conditions: {"layers_and_props_verified":"The request includes component code or a layer composition in an editor.", "fallback_usable":"The work produces or changes an effect rendered in a web page or component.", "render_and_budget":"The result has a runnable preview in the host or target project. Disclose missing browser, device or editor access."}
intents: [{"id": "shaders.webgpu", "description": "Design, install, edit or troubleshoot Shaders WebGPU layers, masks, dynamic props or custom WGSL for a requested effect or a brief needing live optical rendering, including device fallback and performance fixes.", "excludes": ["Stills, routine UI, CSS motion, unrelated GLSL and full 3D scenes do not require Shaders."]}]
needs: [{"capability": "tactile-visual-assets", "label": "new artwork needed", "when": "The effect needs a newly commissioned tactile concept or kit. Skip for supplied or recorded art, direct edits and procedural effects alone.", "reason": "Preserve the kit’s mask, composition and fallback."}]
tools: [{"name":"file-access","purpose":"Inspect the host framework, lockfile, existing artwork, components and source code and implement requested changes.","required":false},{"name":"shell","purpose":"Use the project package manager and run type checks or builds when code is requested.","required":false},{"name":"shaders-mcp","purpose":"Use the Shaders editor and install guides when a connected canvas is available for design.","required":false},{"name":"web","purpose":"Consult the matching component and custom-shader documentation for exact props and ranges.","required":false},{"name":"browser","purpose":"Inspect a running composition, fallback, input, mobile cost and reduced motion.","required":false}]
hooks: []
conflicts: []
reads: ["tactile_direction", "tactile_assets", "design_file", "brand_guidelines", "brand_tokens", "palette", "layout", "constraints", "motion-spec", "reduced-motion"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# WebGPU effects with Shaders

## Behavior

Open only relevant sections of `<package_root>/scripts/shaders/SKILL.source.md`. The pinned original wins except for the coexistence decisions below. Consult `<package_root>/scripts/shaders/components.md` when selecting layers.

1. Establish the exact target and the interaction or optical behavior that warrants the effect. Honor project constraints, approved brand and motion budget. When provided, take `tactile_direction` and `tactile_assets` as a pair. Reuse the clean base, normalized mask, anchor, finish coverage and fallback. Keep the approved copy area quiet. Avoid applying a baked finish twice.
2. Follow “Designing with the Shaders MCP” for new designs in a connected canvas. Its editor and install guides govern that session. If disconnected and the user wants design, mention the optional setup once and proceed in code when appropriate. Keep code edits in the target project. No automatic account setup, server registration or global installs.
3. For code, inspect the existing framework, installed version and lockfile. Follow “Setting up a project” and “Framework idioms”. Use the project's package manager for `shaders` only if needed. Keep client boundaries and protect local edits. Use `shaders/react`, `shaders/vue`, `shaders/svelte`, `shaders/solid` or `createShader` from `shaders/js`. Size the outer component and leave the internal canvas alone.
4. Use “Composing an effect”, “Dynamic props”, “Recipes” and “Picking components” as needed. Draw sources before input-dependent effects, use siblings by default, nest only to isolate a pass. Bind a hidden mask by ID. For a tactile lens scope FlutedGlass to the artwork with a mask and leave the headline in HTML. For a simple shape use a supported shape effect. Verify props and ranges against the installed types and matching component docs. If no component fits, follow “Writing a component that doesn't exist” for `defineShader`, WGSL and `CustomShader`. Keep actual spatial scenes in the site pipeline.
5. Apply “Keeping effects fast” and “Don't”. Animate runtime props, hide unused layers with `visible`, avoid duplicate render loops, release resources on unmount and make decorative layers transparent to input. Keep readable HTML and a matching static image or CSS background underneath. Show the still during SSR, unsupported WebGPU, failed initialization or device loss. Respect `prefers-reduced-motion` and live preference changes. Test the fallback independently of a successful render. Never count a visible underlay as a working shader.

## Output handoff

Submit `shader_effect` with the component or canvas location, framework/version, host mount, dimensions, referenced assets and mask, controls, fallback, motion behavior and evidence or gaps. A page may mount this component once without rebuilding the art. For an editor-only result record the frame and distinguish it from installed code. Do not edit the managed map.

## Checks

- **effect_scoped** — identify the requested effect and its bounds, preserve copy, actions and supplied material direction.
- **layers_and_props_verified** — trace each input and mask, verify component APIs and check compilation or the editor result as available.
- **fallback_usable** — exercise reduced motion and missing or failed WebGPU. Verify content, contrast and controls at narrow and wide sizes.
- **render_and_budget** — inspect real rendering and interaction, compare with the fallback, check errors, pass count and frame pacing on target devices. Report hardware and measurements, or clearly identify untested paths.

## Sources

- Source: shaders — Shader Effects Inc., MIT, v5.0.1, `skills/shaders/SKILL.md` and `skills/shaders/components.md`. The latter is a generated index. Its upstream build script is unnecessary at runtime.
- Changes for coexistence (ADR-0017): MUIUX owns selection. Preserve the connected editor path without registering an MCP server. MUIUX supplies accessible static alternatives and verification for the renderer's transparent unsupported state. The source's engine choice is scoped to its effect, leaving page structure, 3D scenes and unrelated engines with their owners. Use host inspection when available and disclose what still needs visual confirmation.
- Relations: “Composing an effect” consumes `tactile-visual-assets` steps 1–5 only for a new material brief (one conditional step). For supplied art or an isolated code edit start here. Read recorded brand, layout and motion decisions. Bespoke-website, visual-direction or scroll-storytelling can mount the result as part of a larger build. Only requested integration incurs a project dependency or editor call.
