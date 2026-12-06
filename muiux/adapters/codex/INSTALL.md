# MUIUX on codex

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/muiux` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/muiux-web-design`, `skills/muiux-product-design`, `skills/muiux-design-review`, `skills/muiux-ux`, `skills/muiux-polish`, `skills/muiux-motion`, `skills/muiux-design-file`, `skills/muiux-brand` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/muiux`. Open `skills/muiux/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python muro.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `landing-page-design`, `figma-designer`, `motion-design`, `gsap-scrolltrigger`, `ui-ux-pro-max`, `discovery-questions`, `frontend-aesthetic-direction`, `wireframe`, `make-a-prototype`, `make-tweakable`, `generate-variations`, `design-system-extract`, `component-extract`, `accessibility-audit`, `ai-slop-check`, `hierarchy-rhythm-review`, `interaction-states-pass`, `polish-pass`, `zero-slop-design`, `define-design`, `create-design-md`, `extract-design`, `review-design-md`, `update-design-md`, `apply-design`, `review-design-drift`, `define-typography`, `define-color-system`, `define-responsive-layout`, `define-interaction-states`, `review-accessibility`, `export-design-tokens`, `enforce-design`, `better-layout`, `better-ui`, `charles-color-analysis`, `charles-polish`, `charles-design-laws`, `charles-design-tips`, `charles-ux-animation`, `scrolltide-ai-studio`, `ux-flow-designer`, `brand`, `banner-design`, `snapai`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with this coordinator for the same requests.

`policy.md`, the Muro system section, registers automatically through `SessionStart` and `SubagentStart` in `hooks/hooks.json`, adding developer instructions on startup, resume, clear, compaction, fork and subagent creation. Codex's own hook trust review and feature policy still apply. Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

## Keys

The tools of this package read these environment variables. This file names them and never holds a value.

- `SNAPAI_API_KEY` (OpenAI, required): Icon and feature graphic generation with OpenAI. The provider needs one credential from any supported route.
- `OPENAI_API_KEY` (OpenAI, required): Icon and feature graphic generation with OpenAI. The provider needs one credential from any supported route.
- `SNAPAI_GOOGLE_API_KEY` (Google AI Studio, required): Icon and feature graphic generation with Google AI Studio. The provider needs one credential from any supported route.
- `GEMINI_API_KEY` (Google AI Studio, required): Icon and feature graphic generation with Google AI Studio. The provider needs one credential from any supported route.

## Install

```sh
codex plugin marketplace add <path of this folder>
codex plugin add muiux@muiux
```

Then open `/hooks` in Codex, trust this plugin's hooks and start a new thread. Codex skips every plugin's hooks until its user reviews them, and asks again when a release changes them, so what this release declares is not active on Codex until that review. No package can skip it.
