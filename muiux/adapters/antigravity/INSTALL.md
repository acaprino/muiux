# MUIUX on antigravity

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/muiux` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/muiux-web-design`, `skills/muiux-product-design`, `skills/muiux-design-review`, `skills/muiux-ux`, `skills/muiux-polish`, `skills/muiux-motion`, `skills/muiux-design-file`, `skills/muiux-brand` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/muiux`. Open `skills/muiux/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python muro.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `landing-page-design`, `figma-designer`, `motion-design`, `gsap-scrolltrigger`, `ui-ux-pro-max`, `discovery-questions`, `frontend-aesthetic-direction`, `wireframe`, `make-a-prototype`, `make-tweakable`, `generate-variations`, `design-system-extract`, `component-extract`, `accessibility-audit`, `ai-slop-check`, `hierarchy-rhythm-review`, `interaction-states-pass`, `polish-pass`, `zero-slop-design`, `define-design`, `create-design-md`, `extract-design`, `review-design-md`, `update-design-md`, `apply-design`, `review-design-drift`, `define-typography`, `define-color-system`, `define-responsive-layout`, `define-interaction-states`, `review-accessibility`, `export-design-tokens`, `enforce-design`, `better-layout`, `better-ui`, `charles-color-analysis`, `charles-polish`, `charles-design-laws`, `charles-design-tips`, `charles-ux-animation`, `scrolltide-ai-studio`, `ux-flow-designer`, `brand`, `banner-design`, `snapai`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with this coordinator for the same requests.

`policy.md`, the Muro system section, registers automatically through the plugin's `rules/AGENTS.md`, which Antigravity merges into its rules while the plugin is enabled (run live on agy 1.5.19). Its own guide says always-on rules share a 20,000-token budget and a rule over it reaches the model as a path to read instead of its text: with large rules of your own or of other plugins, this policy may arrive that way (not run live). Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

## Keys

The tools of this package read these environment variables. This file names them and never holds a value.

- `SNAPAI_API_KEY` (OpenAI, required): Icon and feature graphic generation with OpenAI. The provider needs one credential from any supported route.
- `OPENAI_API_KEY` (OpenAI, required): Icon and feature graphic generation with OpenAI. The provider needs one credential from any supported route.
- `SNAPAI_GOOGLE_API_KEY` (Google AI Studio, required): Icon and feature graphic generation with Google AI Studio. The provider needs one credential from any supported route.
- `GEMINI_API_KEY` (Google AI Studio, required): Icon and feature graphic generation with Google AI Studio. The provider needs one credential from any supported route.

## Install

```sh
agy plugin install <path of this folder>
```

Antigravity IDE shares `~/.gemini/config` with `agy`, so plugins installed here are available to both. Everything this release declares is active from the next session: there is no further step.
