---
id: play-feature-graphic
role: play-feature-graphic
when: —
after: []
outputs: ["play_feature_artwork"]
checks: ["prompt_previewed","artwork_verified"]
intents: [{"id":"ui.play-feature-graphic","description":"Generate 1024×500 Google Play listing artwork and variations with SnapAI, optionally rendering the app name and compositing a local logo.","excludes":["Editable HTML/CSS campaign banners, store submission and launcher icons."]},{"id":"ui.play-feature-graphic-preview","description":"Preview the Google Play feature graphic prompt and resolved SnapAI settings before spending credits.","excludes":["Generating or writing image files."]}]
intent_checks: {"ui.play-feature-graphic":["artwork_verified"],"ui.play-feature-graphic-preview":["prompt_previewed"]}
tools: [{"name":"snapai-cli","purpose":"Run SnapAI fg to send the art brief, spend provider credits, optionally read a local logo and write resized feature graphics. Preview prints locally. Generation authenticates to OpenAI (or the configured compatible endpoint) via SNAPAI_API_KEY / OPENAI_API_KEY, or to Google via SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY. A command-scoped key overrides environment and saved credentials.","required":true}]
hooks: []
conflicts: []
reads: ["brand_guidelines","brand_tokens","app_icon_artwork"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Google Play feature graphic

The pinned CLI implementation wins if a guide differs from command behavior.

## Behavior

1. Check `node --version` (18+) and `npx snapai@1.0.0 --version`. Use the official npm package at that version in the project or npm execution cache. When a dependency is missing, name its official source and install location before installing it and verify its version. Node.js is a prerequisite in the upstream README.
2. Use a wide composition readable at thumbnail size. Keep critical content in the central 80% and allow room for the name or logo. `--app-name` requests text in the enhanced prompt. In raw mode include any required text yourself. `--style` accepts a preset or custom hint. Use a supplied logo or a recorded app icon for `--logo`, positioned left (default), center or right.
3. Run `npx snapai@1.0.0 fg --prompt "<concept>"`. OpenAI defaults to `gpt-2` at 1280×640, earlier GPT image models use 1536×1024 and Gemini requests 16:9. The CLI center-crops, resizes and flattens to opaque 1024×500 PNG or JPEG, then composites any local logo in a 120×120 box. OpenAI JPEG accepts compression 0–100 for generation. OpenAI or Banana Pro can produce up to ten variations, regular Banana and Banana 2 one.
4. For a preview, add `--prompt-only` to the same command and return the final prompt and resolved options. A preview needs no provider credential. For generation, save to `--output` (default `./assets`) and inspect each returned file. Report a partial result with the actual count and paths if a request falls short.

## Specifics

Read `<package_root>/scripts/snapai/docs/FEATURE_GRAPHICS.md` for the requested options and `<package_root>/scripts/snapai/docs/CLI_REFERENCE.md` for the flags. Generation authenticates to OpenAI (or the configured compatible endpoint) via SNAPAI_API_KEY / OPENAI_API_KEY, or to Google via SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY. A command-scoped key overrides environment and saved credentials. `OPENAI_BASE_URL` overrides the saved endpoint. For setup use the configuration guide in the same folder. A provider request can spend credits.

## Output handoff

`play_feature_artwork` is {"mode":"preview|generate","model":"...","prompt":"...","files":[{"path":"...","width":0,"height":0,"format":"..."}],"notes":[]}. Use an empty file list for preview. Return each output as a JSON string. For mapped work submit it with the coordinator's `step` or `record`, `map_id` and `capability`. Read optional prior values from `recorded_outputs`. Only the coordinator writes `<state_dir>/map.md` and `<state_dir>/state.json`.

## Checks

- **prompt_previewed** — the CLI returned the final prompt and model settings in prompt-only mode.
- **artwork_verified** — each listed export opens as an opaque 1024×500 PNG or JPEG. Check the center crop, requested logo placement and app-name spelling. Record any defects and the actual count.

## Sources

- Source: snapai (Code-with-Beto/snapai, MIT, release v1.0.0, commit 54dd1513e2ffa37b66646e3d6767ab8745ff3886). `src/commands/feature-graphic.ts`, `src/utils/fg-prompt.ts`, `image-processing.ts`, `save-images.ts` and provider services define generation, center crop and local compositing.
- The npm distribution at this revision supplies `feature-graphic`; MUIUX carries the original guides and runs the CLI on demand. Generation authenticates to OpenAI (or the configured compatible endpoint) via SNAPAI_API_KEY / OPENAI_API_KEY, or to Google via SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY. A command-scoped key overrides environment and saved credentials.
- Changes for coexistence (ADR-0017): MUIUX selects this command on demand under muiux-brand. The runtime dependency is pinned to the npm distribution corresponding to the source commit.
- Relations: `brand-identity` supplies brand constraints. `mobile-app-icon` can supply the logo file. `banner-design` offers editable HTML/CSS campaign directions when that deliverable is requested. `snapai-config` can supply provider settings before generation.
