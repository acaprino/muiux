---
name: "muiux-extract"
description: "Extract a live website's design language with designlang: tokens, themes and exports, with its palette, type, spacing, WCAG score and components."
disable-model-invocation: true
argument-hint: "URL [designlang flags]"
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# muiux-extract

Invoke the `muiux:muiux` skill now and follow it from its step 1, with `--focus site-design-extraction`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Extract the design language of a live website with designlang and summarize its palette, type and spacing scales, accessibility score, component patterns and notable signals. Ask for the URL if none was given."

What the user typed after the command, if anything, refines it: $ARGUMENTS
