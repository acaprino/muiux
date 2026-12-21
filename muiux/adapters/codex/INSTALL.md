# MUIUX on codex

Install this complete adapter directory as the host's native plugin/package, including its manifest and entrypoint. `skills/muiux` holds the standalone runtime, catalog, license notices and offline `GUIDE.html`. Install the discovery entries `skills/muiux-web-design`, `skills/muiux-product-design`, `skills/muiux-design-review`, `skills/muiux-ux`, `skills/muiux-polish`, `skills/muiux-motion`, `skills/muiux-design-file`, `skills/muiux-brand`, `skills/muiux-design-language`, `skills/muiux-reference-design`, `skills/muiux-bespoke-craft`, `skills/muiux-bundle-analysis` beside it, in the same skills folder: each holds only a SKILL.md that runs the runtime of `skills/muiux`. Open `skills/muiux/GUIDE.html` for this release's illustrated decision graph and commands. The universal fallback is `python mukade.py` inside that folder. See README.md in the source project for current verification limits.

This package absorbs these skills or plugins: `landing-page-design`, `figma-designer`, `motion-design`, `gsap-scrolltrigger`, `ui-ux-pro-max`, `discovery-questions`, `frontend-aesthetic-direction`, `wireframe`, `make-a-prototype`, `make-tweakable`, `generate-variations`, `design-system-extract`, `component-extract`, `accessibility-audit`, `ai-slop-check`, `hierarchy-rhythm-review`, `interaction-states-pass`, `polish-pass`, `zero-slop-design`, `define-design`, `create-design-md`, `extract-design`, `review-design-md`, `update-design-md`, `apply-design`, `review-design-drift`, `define-typography`, `define-color-system`, `define-responsive-layout`, `define-interaction-states`, `review-accessibility`, `export-design-tokens`, `enforce-design`, `better-layout`, `better-ui`, `charles-color-analysis`, `charles-polish`, `charles-design-laws`, `charles-design-tips`, `charles-ux-animation`, `scrolltide-ai-studio`, `ux-flow-designer`, `brand`, `banner-design`, `snapai`, `designlang`, `designtaste`, `design-taste`, `unparalleled`, `unparalleled-skillset`, `unparalleled-ui`, `unparalleled-website`, `tactile-visual-assets`, `shaders`, `bundle-size-sentinel`. If any is installed on this host, switch it off: hosts pick a skill by its description, and an installed original competes with MUIUX for the same requests.

`policy.md`, the Mukade system section, registers automatically through `SessionStart` and `SubagentStart` in `hooks/hooks.json`, which the root `plugin.json` declares in its `com.openai` extension (Codex 0.175.0 or later: see Install), adding developer instructions on startup, resume, clear, compaction, fork and subagent creation. Codex's own hook trust review and feature policy still apply. Install or load the complete adapter as a native plugin/package; copying only its skills does not load the policy. The factory never edits host configuration or changes permissions.

## Keys

The tools of this package read these environment variables. This file names them and never holds a value.

- `SNAPAI_API_KEY` (OpenAI, required): Icon and feature graphic generation with OpenAI. The provider needs one credential from any supported route.
- `OPENAI_API_KEY` (OpenAI, required): SnapAI icon and feature graphic generation with OpenAI (the provider needs one credential from any supported route). designlang does not need it: there it only enables the optional --smart fallback when no Anthropic or Atlas Cloud key is set.
- `SNAPAI_GOOGLE_API_KEY` (Google AI Studio, required): Icon and feature graphic generation with Google AI Studio. The provider needs one credential from any supported route.
- `GEMINI_API_KEY` (Google AI Studio, required): Icon and feature graphic generation with Google AI Studio. The provider needs one credential from any supported route.
- `ANTHROPIC_API_KEY` (Anthropic, optional): designlang --smart: an LLM second opinion on low-confidence page intent, material language and component library calls during an extraction. Optional: extraction runs without it.
- `ATLASCLOUD_API_KEY` (Atlas Cloud, optional): designlang --smart: an LLM second opinion on low-confidence page intent, material language and component library calls during an extraction. Optional: extraction runs without it.
- `ATLAS_CLOUD_API_KEY` (Atlas Cloud, optional): designlang --smart: an LLM second opinion on low-confidence page intent, material language and component library calls during an extraction. Optional: extraction runs without it.

**Commands.** Typed by the user; the model is not offered them. Each hands its request, with the words typed after it, to the `muiux` skill.

- `$muiux:muiux-extract`: Extract a live website's design language with designlang: tokens, themes and exports, with its palette, type, spacing, WCAG score and components.
- `$muiux:muiux-fidelity`: Score how faithfully a clone reproduces a live site with designlang: pixel and motion fidelity, a grade and a ranked correction plan.
- `$muiux:muiux-intent`: Read a design brief into 11 design axes, anti-cliche warnings, starting typography/spacing/motion parameters and font candidates, and detect any existing design system.
- `$muiux:muiux-audit`: Run a report-only deterministic Rust/WASM and Playwright design audit across CSS, HTML, scripts and rendered viewports without changing any files.
- `$muiux:muiux-bundle-size`: Measure JavaScript and CSS build output, report raw and gzip totals and identify the largest files.

Type it as shown, or pick it in `/skills`. Codex does not offer it to the model (`agents/openai.yaml`, `allow_implicit_invocation: false`), which does not lock the model out. Read in Codex's source at 0.174.0; not run live.

## Install

```sh
codex plugin marketplace add <path of this folder>
codex plugin add muiux@muiux
```

Then open `/hooks` in Codex, trust this plugin's hooks and start a new thread. Codex skips every plugin's hooks until its user reviews them, and asks again when a release changes them, so what this release declares is not active on Codex until that review. No package can skip it. The hooks are declared in the `com.openai` extension of the root `plugin.json` (discovered live on Codex CLI 0.177.3, where they were listed for review in `/hooks`; not trusted or run there). Codex releases before 0.175.0 load no hooks from a plugin with a root manifest (read in the Codex source), so they need Codex 0.175.0 or later.
