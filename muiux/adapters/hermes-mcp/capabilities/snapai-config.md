---
id: snapai-config
role: provider-configuration
when: —
after: []
outputs: ["snapai_configuration"]
checks: ["configuration_reported"]
intents: [{"id":"ui.snapai-config","description":"Inspect SnapAI's saved settings or configure its OpenAI or Gemini credentials and compatible OpenAI endpoint, including environment-based CI setup.","excludes":["Generating artwork and general API key administration."]}]
tools: [{"name":"snapai-cli","purpose":"Read masked local configuration or save requested provider keys and endpoint to ~/.snapai/config.json. Generation authenticates to OpenAI (or the configured compatible endpoint) via SNAPAI_API_KEY / OPENAI_API_KEY, or to Google via SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY. A command-scoped key overrides environment and saved credentials.","required":true}]
hooks: []
conflicts: []
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# SnapAI provider configuration

The pinned CLI implementation wins if a guide differs from command behavior.

## Behavior

1. Check `node --version` (18+) and `npx snapai@1.0.0 --version`. Use the official npm package at that version in the project or npm execution cache. When a dependency is missing, name its official source and install location before installing it and verify its version. Node.js is a prerequisite in the upstream README.
2. Read `<package_root>/scripts/snapai/docs/CONFIGURATION.md` for the requested setup. Run `npx snapai@1.0.0 config --show` to inspect saved settings. This reads the local file and masks keys. It does not establish that a provider accepts the key or show which environment override is active.
3. For persistent setup use the requested `config --openai-api-key`, `--google-api-key` or `--openai-base-url` option. Resolve any secret through the host's credential mechanism. Keep values out of the conversation, source control and handoff. For one run use the generation command's key option or environment. In CI expose the chosen repository secret to the generation step.
4. OpenAI resolves its command override, SNAPAI_API_KEY, OPENAI_API_KEY, then saved key. Google resolves its command override, SNAPAI_GOOGLE_API_KEY, GEMINI_API_KEY, then saved key. OPENAI_BASE_URL overrides the saved URL. A custom endpoint receives the OpenAI credential and image request when generating. Remove the saved URL to restore the default when no environment override is set.

## Output handoff

`snapai_configuration` is {"provider":"...","action":"inspect|configure","credential_source":"flag|environment|saved|unknown","endpoint_kind":"custom|default|unknown","verification":"..."}. Report status only. Return each output as a JSON string. For mapped work submit it with the coordinator's `step` or `record`, `map_id` and `capability`. Read optional prior values from `recorded_outputs`. Only the coordinator writes `<state_dir>/map.md` and `<state_dir>/state.json`.

## Checks

- **configuration_reported** — identify which settings were inspected or changed, whether the result concerns saved or runtime settings and how it was verified, with credentials redacted.

## Sources

- Source: snapai (Code-with-Beto/snapai, MIT, release v1.0.0, commit 54dd1513e2ffa37b66646e3d6767ab8745ff3886). `docs/CONFIGURATION.md`, `src/commands/config.ts`, `src/services/config.ts`, `openai.ts` and `gemini.ts` document the saved settings and actual precedence.
- `config --show` is read-only. Setters write the local file. SNAPAI_API_KEY / OPENAI_API_KEY and SNAPAI_GOOGLE_API_KEY / GEMINI_API_KEY are alternative routes to the respective provider key for generation. No credential is needed for local prompt previews.
- Changes for coexistence (ADR-0017): MUIUX selects this command on demand under muiux-brand. The runtime dependency is pinned to the npm distribution corresponding to the source commit.
- Relations: setup can support either artwork capability. Existing credentials allow both to execute directly. Config inspection is independently useful and makes no image request.
