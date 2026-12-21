---
id: design-fidelity
role: reproduction-fidelity
when: —
after: []
outputs: ["fidelity_report"]
checks: ["run_succeeded_or_reported", "verify_score_reported", "fidelity_score_and_plan_reported", "gallery_built_from_reports", "threshold_outcome_stated"]
check_conditions: {"threshold_outcome_stated": "The run passed --min <score> as a gate."}
intent_checks: {"designlang.verify": ["run_succeeded_or_reported", "verify_score_reported", "threshold_outcome_stated"], "designlang.clone-fidelity": ["run_succeeded_or_reported", "fidelity_score_and_plan_reported", "threshold_outcome_stated"], "designlang.fidelity-gallery": ["run_succeeded_or_reported", "gallery_built_from_reports"]}
intents: [{"id": "designlang.verify", "description": "Check how faithfully designlang's extracted tokens capture a live page: rebuild chosen components from them, pixel-diff the render against the page, and report a 0-100 fidelity score with loss heatmaps and the biggest divergences, optionally failing below a minimum as a CI gate.", "excludes": ["Comparing an interface with the project's DESIGN.md is design file inspection (interface drift)."]}, {"id": "designlang.clone-fidelity", "description": "Score how faithfully a clone (often a local dev server) reproduces the site it copies: a full-page pixel diff plus motion fidelity (durations, easings, springs, keyframes, scroll-linked motion, choreography) blended into one 0-100 score with a grade, a ranked correction plan, a shareable card and a loss heatmap, optionally gated by a minimum.", "excludes": ["Building or fixing the clone's code is an engineering change; scoring and frame-by-frame polish of the user's own interface is interface polish."]}, {"id": "designlang.fidelity-gallery", "description": "Build a static, deployable gallery from existing designlang fidelity reports: an index of score cards, best first, with summary stats, and a permalink page with a social card per clone.", "excludes": ["Publishing or deploying the gallery is the user's step."]}]
tools: [{"name": "designlang-cli", "purpose": "Run npx designlang@13.4.1 verify <url>, fidelity <original> --clone <url> or gallery [dir]. verify loads the URL in headless Chromium and writes verify.html and verify.json into --out (default ./design-extract-output). fidelity loads both URLs (a URL without a scheme becomes https://) and writes fidelity.json, fidelity.md, fidelity-card.svg and fidelity-diff.png into --out (default ./design-extract-output). Both replace the fixed names of an earlier run in that folder and exit non-zero below --min. gallery reads the fidelity.json files under [dir] (default ./design-extract-output) and writes index.html and one <slug>/ folder per clone into --out (default ./gallery). --system-chrome uses an installed Google Chrome. npx fetches designlang from npm; install-browser downloads Playwright's Chromium.", "required": true}, {"name": "file-access", "purpose": "Read the fidelity and verify reports to present them.", "required": true}, {"name": "image-inspection", "purpose": "Look at the loss heatmaps and the score card.", "required": false}]
hooks: []
conflicts: []
reads: ["site_design_language"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Design Fidelity (designlang verify, fidelity, gallery)

Measures how close a reproduction is to the original: extracted tokens against the live page, or a clone against the site it copies, and publishes the scores as a static gallery. `<DL>` below stands for `<package_root>/scripts/designlang`; the commands are `<DL>/commands/verify.md`, `<DL>/commands/fidelity.md` and `<DL>/commands/gallery.md`. The pinned CLI wins where a command file differs from it.

## Behavior

1. **Runtime.** Node.js 20 or later (`node --version`; install from nodejs.org). Run `npx designlang@13.4.1 …`: npx fetches the package from npm on first use. The browser is Playwright's Chromium, downloaded by `npx designlang@13.4.1 install-browser` (`--with-deps` adds the Linux system libraries); without it designlang falls back to an installed Google Chrome, and `--system-chrome` uses Chrome directly. `npx designlang@13.4.1 doctor` checks the install. Before installing, say in one line what goes where.
2. **Verify the tokens (designlang.verify).** Without a URL, ask. `npx designlang@13.4.1 verify <url>` (`-c, --components <list>` from button, card, input, nav, default button,card; `--min <score>` exits non-zero below it, a CI gate; `--system-chrome`; `-o`) extracts the page, rebuilds the components from the tokens, renders and pixel-diffs them against the live page. Surface the fidelity score and the biggest divergences, where the rebuild drifts from the site: the honest "did we actually capture it?" signal. The pinned CLI has no `--tokens <file>`: it always extracts the URL again, so a local tokens file cannot be verified this way; say so when asked.
3. **Score a clone (designlang.clone-fidelity).** Without both, ask for the original URL and the clone URL (often a local dev server such as http://localhost:3000). `npx designlang@13.4.1 fidelity <original> --clone <clone-url>` (`--min <score>`; `--motion-runtime` captures real runtime motion and choreography on both sides; `--system-chrome`; `-o`). Read `fidelity.md`; surface the overall score and grade, the visual and motion split and the top correction directives; `fidelity-card.svg` is the shareable card (for example `88% · B · stripe.com`), `fidelity-diff.png` the visual loss heatmap. The loop is measure, read the correction plan, rebuild, run again until the score crosses the user's threshold. Reruns of one clone may share a folder (the newest report replaces the last); separate clones need separate `-o` folders, because the report names are fixed and a gallery reads one `fidelity.json` per clone.
4. **Gallery (designlang.fidelity-gallery).** `npx designlang@13.4.1 gallery [dir]` (default `./design-extract-output`; `-o`, default `./gallery`; `--title`, default "Fidelity Gallery"; `--base-url <url>`, the absolute base so social image links resolve once deployed). With no `fidelity.json` under the folder, score a clone first. It writes `index.html` (score cards best first, with summary stats), `<slug>/index.html` (card, motion table, correction plan) and `<slug>/card.svg`. Report how many clones it found and where the site is; deploying it to a static host (Vercel, Netlify, GitHub Pages) is offered as the user's next step.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. `fidelity_report` is {"kind":"verify|fidelity|gallery","original":"...","clone":"...","score":0,"grade":"...","visual":0,"motion":0,"directives":["..."],"min":null,"passed":null,"files":["..."]}; fields a kind does not produce are null or empty. Return it as a JSON string. For mapped work submit it with the coordinator's `step` or `record`, `map_id` and `capability`. Read optional prior values from `recorded_outputs`. Only the coordinator writes `<state_dir>/map.md` and `<state_dir>/state.json`.

## Specifics

- **What leaves the machine.** The browser loads the named original and clone (a local server stays local); nothing else is sent by these commands.
- **Output folders.** Never the project root. These commands write reports only; the clone's code is changed, when the user asks, in an engineering step of its own.
- A non-zero exit with `--min` is the gate's answer, not a failed run: report the score against the minimum.

## Checks

- **run_succeeded_or_reported** — the command finished and its reports exist (a below-minimum exit included), or its error is reported with the command that failed.
- **verify_score_reported** — the fidelity score and the largest divergences are reported from the verify report.
- **fidelity_score_and_plan_reported** — overall score, grade, the visual and motion parts and the top correction directives are reported from `fidelity.md`.
- **gallery_built_from_reports** — the number of clones found, the index and the per-clone pages are reported with the output path.
- **threshold_outcome_stated** — whether the score met the minimum is stated with the exit status.

## Sources

- Source: designlang (Manavarya09/design-extract, MIT, release v13.4.1, commit 189d5ea0aed63977f4e6d9495b9d9cf4524fae49, pin `release`). Packaged: `commands/verify.md`, `commands/fidelity.md`, `commands/gallery.md`. Read at intake and not packaged: `bin/design-extract.js` (verify, fidelity and gallery options, defaults and output names), `README.md`.
- AI intent mapping: `/verify` → designlang.verify; `/fidelity` → designlang.clone-fidelity; `/gallery` → designlang.fidelity-gallery.
- CLI over guides: `/verify` documents `--tokens <file>`, which the pinned CLI does not have (its options are `-o`, `-c`, `--min`, `--system-chrome`); its suggestion to verify a whole-site system therefore has no flag to act on and is not carried. `/verify` omits `-c, --components`.
- Changes for coexistence (ADR-0017): `$ARGUMENTS` invocation is replaced by the coordinator's step; the commands' pairings (`/extract`, `/verify`, `/site`) are offered as outcomes; deployment of the gallery is offered, not done.
- Runtime dependencies: Node.js 20+ (nodejs.org), designlang 13.4.1 from npm via npx, Playwright's Chromium via `install-browser` or an installed Google Chrome. No credential. Hooks: none in the selection.
- Harmonized by: prompts/harmonizer.md (2026-12-06) — a new role: measuring a reproduction against its original. Kept apart from interface drift, whose reference is the project's `DESIGN.md`.
- Relations:
  - `design-file-inspection` (beside): both measure how far a rendering is from a reference; interface drift's reference is the project's `DESIGN.md`, verify's the live page the tokens came from, fidelity's the original a clone copies.
  - `interface-polish` (complementary, not wired): fidelity's motion part compares a clone's motion with the original's; interface polish verifies and fixes the user's own animations frame by frame. A correction plan can precede a polish pass.
  - `site-design-extraction` (same source, complementary): verify closes the extraction loop on the same URL.
  - Evidence: `commands/verify.md`, `commands/fidelity.md`, `commands/gallery.md` and `bin/design-extract.js` at the pin, read against the neighbours' bodies on 2026-12-06.
