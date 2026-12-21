---
name: "muiux-bundle-size"
description: "Measure JavaScript and CSS build output, report raw and gzip totals and identify the largest files."
disable-model-invocation: true
argument-hint: "[build-dir]"
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# muiux-bundle-size

Invoke the `muiux:muiux` skill now and follow it from its step 1, with `--focus bundle-size-sentinel`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Measure this frontend’s JS and CSS bundle sizes. Treat the optional argument as the build directory, otherwise detect it. Report raw and gzip totals, up to three largest files by gzip and concrete savings opportunities. Leave source and dependencies unchanged."

What the user typed after the command, if anything, refines it: $ARGUMENTS
