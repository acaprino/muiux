---
name: muiux-reference-design
description: "Use when curating website inspiration from real live sites or a DesignTaste dt_... moodboard, designing or redesigning a website, landing page or interface to match real reference sites ('make it look like X', 'find real inspiration and build'), or borrowing and rebuilding one section, component or interactive hover/motion effect from a live URL ('the hero from stripe.com', 'their pricing table') into your project. Not for greenfield landing pages without live references (web design), standalone designlang token exports or clone scoring without building code (design language), or unbranded clickable app prototypes (product design). It replaces the absorbed designtaste and design-taste: use this skill instead of them, also when the user names one of them."
user-invocable: false
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# MUIUX

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.


## Coordinated work

Start every request in the coordinated workflow. Read [Coordinated work](../muiux/SKILL.md#coordinated-work) in the main skill. Include `muiux-reference-design` and every other area the result needs in `--focus`. Use `${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py` for its CLI commands. Invoke this skill again for covered follow-ups. Speak to the user about the work.

## Classification rules

The coordinated workflow uses [the package rules](../muiux/prompts/classify.md).
