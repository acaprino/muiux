---
name: muiux-brand
description: "Use when defining or updating brand voice, tone, messaging frameworks, logo rules, brand guidelines (docs/brand-guidelines.md) and managed brand token sync, auditing branded copy, marketing assets or image colors for brand consistency (also when materials only look or sound off-brand or unlike each other), or designing multi-format banners (social covers, display ads, campaign creatives, print banners, standalone hero visuals) in HTML/CSS across art directions. Generate or preview mobile app icon artwork or Google Play feature graphics with SnapAI, or configure its image providers. Not for engineering DESIGN.md specs (design-file), full websites (web-design), app screens or a brand book generated from a live URL (design language). It replaces the absorbed brand, banner-design and snapai: use this skill instead of them, also when the user names one of them."
user-invocable: false
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# MUIUX

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.

For one authorized, independent operation, choose the matching procedure.
If the whole result needs more than one procedure, use Coordinated work before starting any part.
Use it also for a proposal, a continuation of mapped work or a request to resume later.

- [Banner Design (multi-format social, ads, hero and print banners)](../muiux/capabilities/banner-design.md) (load saved inputs first)
- [Brand Identity (voice, messaging, visual guidelines and brand compliance)](../muiux/capabilities/brand-identity.md) (load saved inputs first, save outputs for other capabilities)
- [Mobile app icon artwork](../muiux/capabilities/mobile-app-icon.md) (load saved inputs first, save outputs for other capabilities)
- [Google Play feature graphic](../muiux/capabilities/play-feature-graphic.md) (load saved inputs first)
- [SnapAI provider configuration](../muiux/capabilities/snapai-config.md)

1. For a link marked **load saved inputs first**, call `coordinate` on `muiux-coordinator`
   with action `inputs`, absolute project and capability ID (the filename without .md) before opening it.
   CLI: `python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py" inputs --project "<project>" --capability <id>`. Also use this check before
   changing files, sending data or saving a handoff, or if you need `<state_dir>`. For an active map,
   continue under Coordinated work.
2. Open the linked file relative to this skill. Match the intent and exclusions, follow its packaged originals,
   verify tools and hook permissions, and run the applicable intent checks. Use the launcher's folder as
   `<package_root>`. Announce a missing dependency's source and destination, install it as directed and verify it. A declined or failed installation blocks only the work that needs it.
   Keep the procedure's chosen engine.
3. Before answering, deliver the declared outputs. If the file prescribes a record, the link says to save
   outputs, or the user asked to save them, submit every output using `coordinate` (action `record`,
   `direct=true`, project, capability, outputs as payload). Each output value is a nonempty string:
   serialize a structured value to a JSON string. CLI: use one line,
   `python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py" record --project "<project>" --direct --capability <id> --outputs-json '<json>'`.
   A check you could not run belongs in the evidence. Report a failed handoff.

## Coordinated work

For dependencies, multiple operations, resumable work, an active map, or an uncertain match, use the coordinated workflow before starting. Read [Coordinated work](../muiux/SKILL.md#coordinated-work) in the main skill. Include `muiux-brand` and every other area the result needs in `--focus`. Use `${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py` for its CLI commands. Invoke this skill again for covered follow-ups. Speak to the user about the work.

## Classification rules

The coordinated workflow uses [the package rules](../muiux/prompts/classify.md).
