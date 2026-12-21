---
applyTo: "**"
---

# Mukade system: MUIUX

MUIUX is a plugin built with Mukade. It is installed so that the work of the skills and plugins it absorbs is done with them, through these skills:

- `muiux-web-design`: Visual Direction (landing page and website); Scroll Storytelling (scroll-driven pages, heroes and handoff prompts); Design Guidance (local design-system search); Canvas Design
- `muiux-product-design`: Aesthetic Direction (no brand, any HTML design); Wireframe (low-fidelity exploration); UI Prototype (interactive, hi-fi); Design Options (hi-fi variations and tweak controls)
- `muiux-design-review`: Design Review (audit and fix); Layout Structure (build, repair and review); Design System Extract (tokens and component inventory)
- `muiux-ux`: UX Flows (end-to-end user flows, diagrams and clickable flow wireframes); UX Laws (design, build and review a screen or a flow); Design Tips (twenty practical checks, build and review)
- `muiux-polish`: Interface Polish (score, fix, verify frame by frame); Surface Polish (radii, optical alignment, shadows, icons); Colour Critique (measure, judge, preview)
- `muiux-motion`: Motion Principles; Interaction Motion (build and review how an interface moves and responds); GSAP ScrollTrigger Implementation; CSS Scroll Animation (No-JS Variant); Scroll Checkpoint Audit (desktop, mobile and reduced-motion scroll QA)
- `muiux-design-file`: Design File (brief and DESIGN.md); Design File Apply (interface changes from DESIGN.md); Design File Inspection (file review, interface drift, accessibility); Design File Integration (token export and code checks)
- `muiux-brand`: Brand Identity (voice, messaging, visual guidelines and brand compliance); Banner Design (multi-format social, ads, hero and print banners); Mobile app icon artwork; Google Play feature graphic; SnapAI provider configuration
- `muiux-design-language`: Site Design Extraction (designlang); Site Design Hand-off (designlang pack, brand book, studio); Site Design Assessment (designlang grade, battle, dna, diff); Site Design Derivation (designlang remix, theme swap, pair); Design Fidelity (designlang verify, fidelity, gallery)
- `muiux-reference-design`: Reference-Led Design (inspiration moodboards, reference pages and borrowed pieces)
- `muiux-bespoke-craft`: Design Reasoning (intent model, Sanzo Wada palettes and 9-step brandkit); Bespoke Application UI (data-dense interfaces, tables, charts and workflows); Bespoke Website Direction (product-derived 2D/3D web experiences, overhauls and positioning copy); Deterministic Design Audit & Measured Polish (Rust/WASM audit, motion telemetry and system-snapped polish); Tactile visual assets; WebGPU effects with Shaders
- `muiux-bundle-analysis`: Bundle Size Sentinel
- `muiux`: the whole catalog, when the work spans several of the skills above or none of them fits

1. Before you do work one of these skills covers, invoke that skill: when the work is the request, when it comes up inside a larger task, and for each later change to it. Do not do it by hand first. Skip invocation only for a trivial, self-contained edit whose exact change the user already specified and that needs none of a skill's method, craft or coordination.
2. When the result needs coordination, name every one of these skills the result needs in the first call. For an independent request, follow the selected skill's own procedure.
3. Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.
4. Tell the user about the work and its choices, not about skills, plans or steps.
5. Do not invoke a skill or plugin that MUIUX absorbs: the skills above stand in for it.
