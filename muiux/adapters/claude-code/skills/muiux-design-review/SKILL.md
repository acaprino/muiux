---
name: muiux-design-review
description: "Use when checking and fixing an existing HTML design or web interface before it is shown or shipped: accessibility (hard-to-read contrast, keyboard, focus, labels), a generic AI or template look, a hierarchy where nothing stands out, uneven spacing rhythm, missing hover, focus, disabled or loading states, or a full polish pass; or setting, reviewing or repairing a code layout that breaks, clips or scrolls sideways (narrow viewports, zoom, RTL, translated text); or extracting design tokens from a brand, codebase, site or screenshots into a tokens file, or inventorying a design's reusable components. Not for measuring a live site with designlang (design language), code review of logic, fact-checking content or edits inside a design tool's file (Figma, FigCraft). It replaces the absorbed accessibility-audit, ai-slop-check, hierarchy-rhythm-review, interaction-states-pass, polish-pass, design-system-extract, component-extract and better-layout: use this skill instead of them, also when the user names one of them."
user-invocable: false
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# MUIUX

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.

For one authorized, independent operation, choose the matching procedure.
If the whole result needs more than one procedure, use Coordinated work before starting any part.
Use it also for a proposal, a continuation of mapped work or a request to resume later.

- [Design Review (audit and fix)](../muiux/capabilities/design-review.md) (load saved inputs first)
- [Design System Extract (tokens and component inventory)](../muiux/capabilities/design-system-extract.md) (load saved inputs first, save outputs for other capabilities)
- [Layout Structure (build, repair and review)](../muiux/capabilities/layout-structure.md) (load saved inputs first)

1. For a link marked **load saved inputs first**, or to revise a result the same procedure saved before,
   call `coordinate` on `muiux` with action `inputs`, absolute project and
   capability ID (the filename without .md) before opening it.
   CLI: `python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" inputs --project "<project>" --capability <id>`. Also use this check before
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
   `python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" record --project "<project>" --direct --capability <id> --outputs-json '<json>'`.
   A check you could not run belongs in the evidence. Report a failed handoff.

## Coordinated work

For dependencies, multiple operations, resumable work, an active map, or an uncertain match, use the coordinated workflow before starting. Read [Coordinated work](../muiux/SKILL.md#coordinated-work) in the main skill. Include `muiux-design-review` and every other area the result needs in `--focus`. Use `${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py` for its CLI commands. Invoke this skill again for covered follow-ups. Speak to the user about the work.

## Classification rules

The coordinated workflow uses [the package rules](../muiux/prompts/classify.md).
