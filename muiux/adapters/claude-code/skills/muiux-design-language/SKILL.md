---
name: muiux-design-language
description: "Use when measuring a live website's design language with designlang: extracting DTCG tokens, Tailwind, shadcn, CSS and Figma variables, a WCAG score and component patterns from a URL, or one canonical system from a whole site; bundling it as a design-system folder, an editorial brand-guidelines book or a local token studio; grading a site, battling two, diffing them or ranking one among real design systems; restyling a site in another vocabulary, recolouring it around a new primary or fusing two sites; or scoring how faithfully extracted tokens or a clone reproduce the original, with a gallery of the scores. Not for tokens read from a codebase or screenshots (design review), the project's own DESIGN.md (design file) or defining the user's brand guidelines (brand). It replaces the absorbed designlang: use this skill instead of them, also when the user names one of them."
user-invocable: false
allowed-tools: Bash(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) Bash(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) PowerShell(python ${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py" *) Read(${CLAUDE_PLUGIN_ROOT}/**) Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# MUIUX

Work in the current checkout. Reuse its dependencies and valid build outputs, and run checks scoped to the task. If the user explicitly requests an isolated checkout, use a Git worktree. For that request, reuse the worktree already assigned to this task. If a new worktree is needed, use the host's native Git worktree tool when available, or run `git worktree add` if the host has no such tool. Use one directory in system temp only when a tool needs scratch files. When the task ends or fails, remove only the scratch files you created in that directory. The coordinator's state directory is reserved for its own metadata.

For one authorized, independent operation, choose the matching procedure.
If the whole result needs more than one procedure, use Coordinated work before starting any part.
Use it also for a proposal, a continuation of mapped work or a request to resume later.

- [Design Fidelity (designlang verify, fidelity, gallery)](../muiux/capabilities/design-fidelity.md) (load saved inputs first)
- [Site Design Assessment (designlang grade, battle, dna, diff)](../muiux/capabilities/site-design-assessment.md) (load saved inputs first)
- [Site Design Derivation (designlang remix, theme swap, pair)](../muiux/capabilities/site-design-derivation.md) (load saved inputs first)
- [Site Design Extraction (designlang)](../muiux/capabilities/site-design-extraction.md) (save outputs for other capabilities)

Use Coordinated work for Site Design Hand-off (designlang pack, brand book, studio).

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

For dependencies, multiple operations, resumable work, an active map, or an uncertain match, use the coordinated workflow before starting. Read [Coordinated work](../muiux/SKILL.md#coordinated-work) in the main skill. Include `muiux-design-language` and every other area the result needs in `--focus`. Use `${CLAUDE_PLUGIN_ROOT}/skills/muiux/mukade.py` for its CLI commands. Invoke this skill again for covered follow-ups. Speak to the user about the work.

## Classification rules

The coordinated workflow uses [the package rules](../muiux/prompts/classify.md).
