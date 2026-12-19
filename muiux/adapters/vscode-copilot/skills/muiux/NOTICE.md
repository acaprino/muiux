MUIUX v0.0.16 — Aggregated NOTICE

The following upstream works are adapted and merged into MUIUX:

- motion-design — MIT (see LICENSES/motion-design.txt)
  Copyright (c) 2025 LottieFiles
  Modified and merged into MUIUX.

- gsap-scrolltrigger — MIT (see LICENSES/gsap-scrolltrigger.txt)
  Copyright (c) 2026 GreenSock
  Modified and merged into MUIUX.

- ai-design-skills — MIT (see LICENSES/ai-design-skills.txt)
  Copyright (c) 2026 Elaya
  Modified and merged into MUIUX.

- ui-ux-pro-max — MIT (see LICENSES/ui-ux-pro-max.txt)
  Copyright (c) 2024 Next Level Builder
  Modified and merged into MUIUX.

- claude-design-system-prompt — MIT (see LICENSES/claude-design-system-prompt.txt)
  Copyright (c) 2026 Trystan Sarrade
  Modified and merged into MUIUX.

- zero-slop-design — MIT (see LICENSES/zero-slop-design.txt)
  Copyright (c) 2026 zero-slop-design contributors
  Modified and merged into MUIUX.
  Third-party notices for material included in this source: scripts/zero-slop-design/THIRD_PARTY_NOTICES.md

- better-layout — MIT (see LICENSES/better-layout.txt)
  Copyright (c) 2026 Jakub Krehel
  Modified and merged into MUIUX.

- charles-skills — MIT (see LICENSES/charles-skills.txt)
  Copyright (c) 2026 Charles Liu
  Modified and merged into MUIUX.

- scrolltide-ai-studio — MIT (see LICENSES/scrolltide-ai-studio.txt)
  Copyright (c) 2026 Scrolltide
  Modified and merged into MUIUX.

- ux-flow-designer — MIT (see LICENSES/ux-flow-designer.txt)
  Copyright (c) 2026 Thomas Praun
  Modified and merged into MUIUX.

- better-ui — MIT (see LICENSES/better-ui.txt)
  Copyright (c) 2026 Jakub Krehel
  Modified and merged into MUIUX.

- snapai — MIT (see LICENSES/snapai.txt)
  Copyright (c) 2025 Code with Beto LLC
  Modified and merged into MUIUX.

- designlang — MIT (see LICENSES/designlang.txt)
  Copyright (c) 2024 Manavarya Singh
  Modified and merged into MUIUX.

- designtaste — MIT (see LICENSES/designtaste.txt)
  Copyright (c) 2026 Ethan Rogers and DesignTaste contributors
  Modified and merged into MUIUX.

- unparalleled — MIT (see LICENSES/unparalleled.txt)
  Copyright (c) 2026 Subhradeep Sarkar
  Modified and merged into MUIUX.
  Third-party notices for material included in this source: scripts/unparalleled/.agents/skills/unparalleled/engine/palettes/SOURCES.md

- modern-web-guidance — Apache-2.0 (see LICENSES/modern-web-guidance.txt)
  Modified and merged into MUIUX.
  Third-party notices for material included in this source: scripts/modern-web-guidance/README.md

- shaders — MIT (see LICENSES/shaders.txt)
  Copyright (c) 2026 Shader Effects Inc.
  Modified and merged into MUIUX.

- bundle-size-sentinel — MIT (see LICENSES/bundle-size-sentinel.txt)
  Copyright (c) 2026 Stefan Petrovici
  Modified and merged into MUIUX.

Runtime Dependencies (Not Bundled):
  - gsap (3): GSAP Standard License (target project dependency, not bundled by Muro)
  - A design tool integration of the host: Figma MCP with figma-use, FigCraft's MCP server, or another canvas editor's (): External host integration, not bundled by Muro
  - Python 3.10+ (standard library) (): PSF runtime prerequisite, not bundled by Muro
  - Node.js 18+ (standard library) for optional brand helper scripts (): MIT runtime prerequisite, not bundled by Muro
  - Python 3 with numpy and Pillow, for charles-color-analysis's color.py (): PSF, BSD-3-Clause and MIT-CMU runtime prerequisites, not bundled by Muro
  - Node.js 18 or newer with playwright-core 1.63.0 and sharp 0.35.5 (npm install --prefix into the packaged charles-polish/scripts folder), for the capture and measuring scripts (): MIT (Node.js), Apache-2.0 (playwright-core, sharp; sharp's prebuilt libvips is LGPL-3.0-or-later); installed at run time, not bundled by Muro
  - Google Chrome or Chromium (color.py shot, web-frames.mjs); ffmpeg for recordings; Xcode's simctl and Swift with Vision on macOS (): External programs of the host, not bundled by Muro
  - Node.js 18+ with Playwright (or playwright-core + installed Chrome/Edge) for scripts/scrollshot.mjs (): MIT (Node.js), Apache-2.0 (Playwright); installed at run time in the target project when missing, not bundled by Muro
  - Scrolltide MCP (optional remote MCP server for searching and pulling full builds on Scrolltide Yearly/Lifetime plans) (): External remote service, not bundled by Muro; used only when the user has connected it
  - snapai (1.0.0): MIT
  - Node.js with npm/npx (>=18): MIT and included third-party licenses
  - designlang (13.4.1): MIT
  - Node.js with npm/npx (>=20): MIT and included third-party licenses
  - Chromium for the bundled Playwright (designlang install-browser), or an installed Google Chrome (the build matching playwright ^1.61.0): BSD-3-Clause and included third-party licenses (Chromium); Google Chrome under its own terms
  - Node.js (>=22): MIT and included third-party licenses
  - playwright (with Chromium) (^1.65.2): Apache-2.0 (Playwright); BSD-3-Clause and included third-party licenses (Chromium)
  - DesignTaste MCP server (https://designtaste.wtf/api/mcp/, optional remote Streamable HTTP, zero-auth) (): External hosted service (MIT server code, third-party editorial website references under CONTENT_POLICY.md), not bundled by Muro
  - Node.js (>=20): MIT and included third-party licenses
  - playwright (with Chromium) for capture.mjs, check-design-sync.mjs and inspect-motion.mjs (): Apache-2.0 (Playwright); BSD-3-Clause and included third-party licenses (Chromium)
  - color-intelligence CLI (optional external Python tool on PATH; Node Wada palette library, check-contrast.mjs and score-palette.mjs provide the packaged Node-only route) (): External tool, not bundled by Muro (upstream nested packages/color-intelligence/LICENSE modifies Apache-2.0 Section 8)
  - shaders (5.0.1): MIT
