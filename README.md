# MUIUX

MUIUX is a standalone Design, UX, UI, motion and `DESIGN.md` skill package built with
[Muro](https://github.com/acaprino/muro), split out from
[MPilot](https://github.com/acaprino/mpilot).

It carries 44 on-demand capabilities across 12 entries, with 18 pinned sources
and owner-supplied instructions. Muro supplies discovery instructions. MUIUX
adds no package-specific session policy.

[Bundle Size Sentinel](https://github.com/petrovicistefan/claude-code-plugins/tree/0b19c0dd919c2b5e0b992fb1610ef2ca427a357f/bundle-size-sentinel)
by Stefan Petrovici is available through `muiux-bundle-analysis`. Ask whether
a new npm dependency is worth its cost in the browser, or run
`/muiux-bundle-size dist` on hosts with commands. The local Python 3 reporter
shows raw and gzip totals for JavaScript and CSS and ranks the largest files.
Ask it to save a JSON baseline outside the build folder to compare the next build.

The `muiux-bespoke-craft` entry covers tactile artwork and optional
[Shaders v5.0.1](https://github.com/shader-effects-inc/shaders/tree/v5.0.1)
WebGPU effects. For a refracting glass hero, `tactile-visual-assets` can prepare
the base image, mask and still. Then `shader-effects` uses those layers for
live refraction while the page keeps the headline and controls in HTML.
Static art and lightweight SVG/CSS loops work independently. Existing shaders
can be edited directly. The MIT-licensed skill and component index ship locally.
Only projects using the renderer need the `shaders` dependency.

The existing motion, design review and product design entries use selected
[Modern Web Guidance v1.0.4](https://github.com/GoogleChrome/modern-web-guidance/tree/v1.0.4)
guides locally for native transitions, scroll timelines, adaptive layouts,
prototype controls and accessibility. The guides are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under Apache-2.0.

This repository is a plugin store. Its only source is one file, **`muiux.mp`**,
MUIUX's Muro project: the package, its inputs at their pinned commits, the
records, the history and the built plugin. The plugin and marketplaces are generated
from that file at each release.

## Changing MUIUX

Open `muiux.mp` in Muro, change the project there, and release it:

```sh
muro project release muiux.mp
```

## The tests

After running the [local lab](AGENTS.md), use the same shell and unpacked
project for a focused test of the exported plugin.

```sh
python -m pytest -q tests/test_host_route.py
```

## Unparalleled and design checks

The pinned [Unparalleled Skillset](https://github.com/Phantom-Con-Artist/unparalleled-skillset)
supplies the brief and audit tools. Use `/muiux-intent` for the eleven-axis brief
and `/muiux-audit` for a report. Request a measured repair explicitly to get edits
and before/after evidence. The separate designlang commands `/muiux-extract` and
`/muiux-fidelity` extract a site's design language and compare it with a clone.
Hosts without commands can use the equivalent task in the plugin guide.

The routing cases travel with the project. Four additional Italian cases live in
`.github/store-lab.json`. To test the Codex export from a directory with Playwright
and Chromium available, set `MUIUX_STORE` to this repository and run

```sh
node "$MUIUX_STORE/tests/live/unparalleled.mjs" "$MURO_PROJECT/release/muiux/adapters/codex/skills/muiux"
```

The browser probe checks role conversion, a rendered palette, overflow and clipped
controls. A clean WASM result alone cannot certify interaction or accessibility.

## Store lab

For each new version, the [release workflow](.github/workflows/release.yml) checks
the project, rebuilds from packaged inputs, replays the carried plugin and runs the
store tests before publication. The [local procedure](AGENTS.md) explains how to
inspect missing intents and ambiguous alternatives. Replay uses declared answers.
Evaluate model routing and activation separately.
