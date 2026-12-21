---
name: "muiux-audit"
description: "Run a report-only deterministic Rust/WASM and Playwright design audit across CSS, HTML, scripts and rendered viewports without changing any files."
disable-model-invocation: true
argument-hint: "[path or url]"
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# muiux-audit

Invoke the `muiux:muiux` skill now and follow it from its step 1, with `--focus deterministic-design-audit`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Run a report-only deterministic Unparalleled WASM audit (and Playwright viewport captures when a browser is available) against the target path or URL, respecting any detected codebase design system, and report the combined layout verdict, primary action visibility, original WASM counts and top three visitor-impacting findings without modifying project files."

What the user typed after the command, if anything, refines it: $ARGUMENTS
