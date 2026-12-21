---
name: muiux-web-design
description: "Use when building or restyling a website, landing page (offer, copy, outline, typeface, colours, layout), scrollytelling page or cinematic hero (scroll film, layered parallax, self-drawing path, sideways reel, video hero) or a full-source builder handoff prompt (Lovable, Bolt, v0, Cursor), asking which design system or UX rules suit an app screen or component, or editing designs in Figma, FigCraft or another canvas editor. Not for clickable HTML app prototypes, or inspiration moodboards, reference-anchored clones and borrowed live sections (reference design). It replaces the absorbed landing-page-design, scrolltide-ai-studio, figma-designer and ui-ux-pro-max: use this skill instead of them, also when the user names one of them."
user-invocable: false
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# MUIUX

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.

For one authorized, independent operation, choose the matching procedure.
If the whole result needs more than one procedure, use Coordinated work before starting any part.
Use it also for a proposal, a continuation of mapped work or a request to resume later.

- [Design Guidance (local design-system search)](../muiux/capabilities/design-guidance.md) (save outputs for other capabilities)

Use Coordinated work for Canvas Design, Scroll Storytelling (scroll-driven pages, heroes and handoff prompts), Visual Direction (landing page and website).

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

For dependencies, multiple operations, resumable work, an active map, or an uncertain match, use the coordinated workflow before starting. Read [Coordinated work](../muiux/SKILL.md#coordinated-work) in the main skill. Include `muiux-web-design` and every other area the result needs in `--focus`. Use `${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py` for its CLI commands. Invoke this skill again for covered follow-ups. Speak to the user about the work.

## Classification rules

The coordinated workflow uses [the package rules](../muiux/prompts/classify.md).
