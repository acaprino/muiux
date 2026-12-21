---
name: "muiux-intent"
description: "Read a design brief into 11 design axes, anti-cliche warnings, starting typography/spacing/motion parameters and font candidates, and detect any existing design system."
disable-model-invocation: true
argument-hint: "BRIEF [--kind website|ui]"
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# muiux-intent

Invoke the `muiux:muiux` skill now and follow it from its step 1, with `--focus design-reasoning`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Run the offline Unparalleled intent model (and existing design-system detector when inside a codebase) on the supplied brief, and report the 11 design axes, driving clauses, cliche warnings, starting parameters and font candidates in plain words. Ask for the brief if none was given."

What the user typed after the command, if anything, refines it: $ARGUMENTS
