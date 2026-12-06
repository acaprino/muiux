---
name: "muiux-fidelity"
description: "Score how faithfully a clone reproduces a live site with designlang: pixel and motion fidelity, a grade and a ranked correction plan."
disable-model-invocation: true
argument-hint: "<original-url> --clone <clone-url> [--min <score>]"
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/muro.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# muiux-fidelity

Invoke the `muiux:muiux` skill now and follow it from its step 1, with `--focus design-fidelity`. Classify the request below with the user's refinements. The request and refinements are inputs to that handoff.

Request (JSON string): "Score with designlang how faithfully a clone reproduces its original site, and report the overall score, grade, visual and motion split and the top corrections. Ask for the original and the clone URL if either is missing."

What the user typed after the command, if anything, refines it: $ARGUMENTS
