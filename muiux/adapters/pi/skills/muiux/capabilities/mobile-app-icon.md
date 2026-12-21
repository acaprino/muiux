---
id: mobile-app-icon
role: mobile-app-icon
when: —
after: []
outputs: ["app_icon_artwork"]
checks: ["prompt_previewed","artwork_verified"]
intents: [{"id":"ui.app-icon","description":"Generate square mobile app icon artwork and variations from a description using SnapAI, with presets, custom or raw prompts and provider-specific output controls.","excludes":["SVG interface icons, platform asset-catalog wiring and Google Play feature graphics."]},{"id":"ui.app-icon-preview","description":"Preview the resolved SnapAI icon prompt, style and model settings without generating artwork.","excludes":["Generating or writing image files."]}]
intent_checks: {"ui.app-icon":["artwork_verified"],"ui.app-icon-preview":["prompt_previewed"]}
tools: [{"name":"snapai-cli","purpose":"Run SnapAI icon to send the prompt, spend provider credits and write returned images under the selected output directory. Preview prints locally. Generation authenticates to OpenAI (or the configured compatible endpoint) via SNAPAI_API_KEY / OPENAI_API_KEY, or to Google via SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY. A command-scoped key overrides environment and saved credentials.","required":true}]
hooks: []
conflicts: []
reads: ["brand_guidelines","brand_tokens"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Mobile app icon artwork

The pinned CLI implementation wins if a guide differs from command behavior.

## Behavior

1. Check `node --version` (18+) and `npx snapai@1.0.0 --version`. Use the official npm package at that version in the project or npm execution cache. When a dependency is missing, name its official source and install location before installing it and verify its version. Node.js is a prerequisite in the upstream README.
2. Describe one dominant symbol, filling the square with a centered silhouette and a full-bleed background. Use supplied brand colors or read recorded brand guidance. The default enhancer avoids icon plates, text, rounded masks and device frames. `--use-icon-words` opts into that vocabulary. `--raw-prompt` bypasses enhancement, with a supplied style still dominant. Use a preset or a custom material/lighting hint.
3. Run `npx snapai@1.0.0 icon --prompt "<concept>"`. OpenAI defaults to `gpt-2`, requests 1024×1024 and supports PNG, JPEG or WebP. Transparent backgrounds require `gpt-1` or `gpt-1.5` and PNG/WebP. Compression 0–100 applies to JPEG/WebP. For Gemini, regular `banana` and `banana-2` produce one image. `--thinking minimal|max` is for `banana-2`. OpenAI and `banana --pro` support 1–10 variations. Pro offers 1K/2K/4K and prompts for confirmation for five or more icons. Preserve the actual Gemini dimensions and MIME format.
4. For a preview, add `--prompt-only` to the same command and return the final prompt and resolved options. A preview needs no provider credential. For generation, save to `--output` (default `./assets`) and inspect each returned file. Report a partial result with the actual count and paths if a request falls short.

## Specifics

Read `<package_root>/scripts/snapai/docs/ICON_GENERATION.md` for the requested options and `<package_root>/scripts/snapai/docs/CLI_REFERENCE.md` for the flags. Generation authenticates to OpenAI (or the configured compatible endpoint) via SNAPAI_API_KEY / OPENAI_API_KEY, or to Google via SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY. A command-scoped key overrides environment and saved credentials. `OPENAI_BASE_URL` overrides the saved endpoint. For setup use the configuration guide in the same folder. A provider request can spend credits.

## Output handoff

`app_icon_artwork` is {"mode":"preview|generate","model":"...","prompt":"...","files":[{"path":"...","width":0,"height":0,"format":"..."}],"notes":[]}. Use an empty file list for preview. Return each output as a JSON string. For mapped work submit it with the coordinator's `step` or `record`, `map_id` and `capability`. Read optional prior values from `recorded_outputs`. Only the coordinator writes `<state_dir>/map.md` and `<state_dir>/state.json`.

## Checks

- **prompt_previewed** — the CLI returned the final prompt and model settings in prompt-only mode.
- **artwork_verified** — each reported file opens, matches the requested count and supported settings, and has measured dimensions and format. Disclose mismatches.

## Sources

- Source: snapai (Code-with-Beto/snapai, MIT, release v1.0.0, commit 54dd1513e2ffa37b66646e3d6767ab8745ff3886). `src/commands/icon.ts`, `src/utils/icon-prompt.ts`, `styleTemplates.ts`, `validation.ts`, `save-images.ts` and `src/services/{openai,gemini}.ts` define prompt, validation and file behavior.
- The npm distribution at this revision supplies `icon`; MUIUX carries the original guides and runs the CLI on demand. Generation authenticates to OpenAI (or the configured compatible endpoint) via SNAPAI_API_KEY / OPENAI_API_KEY, or to Google via SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY. A command-scoped key overrides environment and saved credentials.
- Changes for coexistence (ADR-0017): MUIUX selects this command on demand under muiux-brand. The runtime dependency is pinned to the npm distribution corresponding to the source commit.
- Relations: `brand-identity` supplies visual guidance before generation and can audit the resulting asset. `play-feature-graphic` may use the saved icon as its local logo. `surface-polish` works on interface icon strokes and states in code. `snapai-config` provides credentials when needed. None is a mandatory preceding stage.
