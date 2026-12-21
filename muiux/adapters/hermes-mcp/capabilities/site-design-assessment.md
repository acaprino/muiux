---
id: site-design-assessment
role: site-design-assessment
when: —
after: []
outputs: ["site_design_assessment"]
checks: ["run_succeeded_or_reported", "grade_headline_reported", "battle_verdict_reported", "dna_placement_reported", "diff_or_history_reported", "outputs_kept_out_of_project_files"]
intent_checks: {"designlang.grade": ["run_succeeded_or_reported", "grade_headline_reported", "outputs_kept_out_of_project_files"], "designlang.battle": ["run_succeeded_or_reported", "battle_verdict_reported", "outputs_kept_out_of_project_files"], "designlang.dna": ["run_succeeded_or_reported", "dna_placement_reported", "outputs_kept_out_of_project_files"], "designlang.diff": ["run_succeeded_or_reported", "diff_or_history_reported", "outputs_kept_out_of_project_files"]}
intents: [{"id": "designlang.grade", "description": "Grade a live site's design system with designlang: a shareable Design Report Card with a letter grade over 8 dimensions, evidence (palette, type, rhythm), strengths and fixes, as HTML, Markdown and JSON, with an optional SVG badge.", "excludes": ["Auditing and fixing the accessibility, generic look, hierarchy or states of an HTML design is design review.", "Scoring how faithfully a rebuild or a clone reproduces a site is design fidelity."]}, {"id": "designlang.battle", "description": "Compare two live sites head to head with designlang: one graded battle card over 8 dimensions, bar by bar, with a verdict line, as HTML, Markdown and JSON.", "excludes": ["Fusing two sites into one identity is site design derivation; a plain token diff of two sites is the diff intent."]}, {"id": "designlang.dna", "description": "Place a live site's design in designlang's measured design space (a 30-feature vector of colour, type, space, shape and motion): nearest real design systems, per-axis percentiles, outlier axes, the features behind its look and which axes to move toward a target look; optionally build a corpus of chosen sites to rank against.", "excludes": ["Recommending a design system for a product from packaged data is design guidance."]}, {"id": "designlang.diff", "description": "Compare the extracted design languages of two URLs as a Markdown and HTML diff, or list the saved extraction history of one site to see how its design changed.", "excludes": ["Comparing an interface with the project's DESIGN.md is design file inspection."]}]
tools: [{"name": "designlang-cli", "purpose": "Run npx designlang@13.4.1 grade <url>, battle <urlA> <urlB>, dna <url>, dna-corpus <urls...>, diff <urlA> <urlB> or history <url>. All but history load the URLs in headless Chromium. grade (*.grade.html, .md, .json, with --badge an SVG), battle (<a>-vs-<b>.battle.*) and dna (*-dna.json, *-dna.md) write into --out (default ./design-extract-output), diff into ./design-diff-output (diff.md, diff.html), replacing same-named files. dna-corpus without -o overwrites the corpus shipped inside the installed designlang package (the npx cache), which every later dna without --corpus ranks against; with -o it writes that file. history reads ~/.designlang/<host>.json. --open opens the default browser. npx fetches designlang from npm; install-browser downloads Playwright's Chromium.", "required": true}, {"name": "file-access", "purpose": "Read the generated Markdown reports to present them.", "required": true}]
hooks: []
conflicts: []
reads: ["site_design_language"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Site Design Assessment (designlang grade, battle, dna, diff)

Judges and compares live sites from measurements: an absolute grade, a head-to-head card, a place among real design systems, or a raw diff. `<DL>` below stands for `<package_root>/scripts/designlang`; the commands are `<DL>/commands/grade.md`, `<DL>/commands/battle.md` and `<DL>/commands/dna.md`, and `diff`/`history` are in `<DL>/skills/extract-design/SKILL.source.md`, `## Additional Commands`. The pinned CLI wins where they differ from it.

## Behavior

1. **Runtime.** Node.js 20 or later (`node --version`; install from nodejs.org). Run `npx designlang@13.4.1 …`: npx fetches the package from npm on first use. The browser is Playwright's Chromium, downloaded by `npx designlang@13.4.1 install-browser` (`--with-deps` adds the Linux system libraries); without it designlang falls back to an installed Google Chrome. `npx designlang@13.4.1 doctor` checks the install. Before installing, say in one line what goes where.
2. **Grade (designlang.grade).** Without a URL, ask. `npx designlang@13.4.1 grade <url>` (`--format html|md|json|svg|all`, default all; `--badge` adds a shields.io-style SVG for a README; `-n <name>`; `--open`). Read `*.grade.md`; surface the grade (A–F, score, 8 dimensions), the top 3 strengths and the top 3 issues; offer to open the HTML. When the user wants a live badge URL instead of local files, the source's hosted one is `![Design Score](https://designlang.app/badge/<host>.svg)` (blob-cached 24 h).
3. **Battle (designlang.battle).** With fewer than two URLs, ask for both. `npx designlang@13.4.1 battle <urlA> <urlB>` (`--format html|md|json|all`, `-n`, `--open`) extracts both in parallel (about 30 s) and writes `<a>-vs-<b>.battle.html`, `.md` and `.json`. Read the Markdown; show the verdict line ("X wins" or "tie") and the per-dimension table, highlight the widest gaps, offer to open the card; a badge per side pairs with it.
4. **DNA (designlang.dna).** `npx designlang@13.4.1 dna <url>` (`--corpus <file>`, `-n`, `--out`); read `*-dna.md`. Every number is a rank against a corpus, not a letter. **Distance** is the mean absolute difference over the features both designs have (0.14: the average feature is 14% of its range apart). **Percentiles** are ranks within the corpus, not judgements: far from the middle is unusual, which may be the intent. **Coverage** is how much of the vector was measurable: a comparison built from a third of the features is a weaker claim, and say so. Summarize the nearest systems and what separates them, the outlier axes and, when the user aims at a target look, which axes to move and in which direction. To rank against the user's own set (their products, competitors), offer `npx designlang@13.4.1 dna-corpus <urls...>`: without `-o` it replaces the corpus shipped with the installed designlang that every later `dna` ranks against; with `-o <file>` it writes that file for `dna --corpus <file>`. Name which before running it.
5. **Diff and history (designlang.diff).** `npx designlang@13.4.1 diff <urlA> <urlB>` (`-o`, default `./design-diff-output`) writes `diff.md` and `diff.html`; read `diff.md` and report what changed. `npx designlang@13.4.1 history <url>` lists the extractions saved for that host (earlier extractions write them unless `--no-history`); with none, say so.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. `site_design_assessment` is {"kind":"grade|battle|dna|diff|history","urls":["..."],"files":["..."],"headline":"...","highlights":["..."],"notes":[]}. Return it as a JSON string. For mapped work submit it with the coordinator's `step` or `record`, `map_id` and `capability`. Read optional prior values from `recorded_outputs`. Only the coordinator writes `<state_dir>/map.md` and `<state_dir>/state.json`.

## Specifics

- **Output folders.** Never the project root. A rerun replaces same-named reports: give `-n` or a new `--out` to keep an earlier one.
- **What leaves the machine.** The browser loads each named URL; nothing else is sent by these commands. The hosted badge is a URL the user may paste; this step requests nothing from designlang.app.
- A grade or a battle measures the rendered site; it fixes nothing. When the user wants their own pages fixed after a low grade, design review does that in its own step.

## Checks

- **run_succeeded_or_reported** — the command finished and its reports exist, or its error is reported with the command that failed.
- **grade_headline_reported** — grade, score, the 8 dimensions, top 3 strengths and top 3 issues are reported from `*.grade.md`.
- **battle_verdict_reported** — the verdict line, the per-dimension table and the widest gaps are reported from the battle Markdown.
- **dna_placement_reported** — nearest systems, outlier axes and the coverage behind them are reported from `*-dna.md`, with the corpus ranked against.
- **diff_or_history_reported** — the differences from `diff.md`, or the saved history entries (or that there are none), are reported.
- **outputs_kept_out_of_project_files** — no project file was written or replaced; reports stay in their output folders.

## Sources

- Source: designlang (Manavarya09/design-extract, MIT, release v13.4.1, commit 189d5ea0aed63977f4e6d9495b9d9cf4524fae49, pin `release`). Packaged: `commands/grade.md`, `commands/battle.md`, `commands/dna.md`, and `skills/extract-design/SKILL.md` (as `SKILL.source.md`) for diff and history. Read at intake and not packaged: `bin/design-extract.js` (options, defaults, the corpus default of `dna-corpus`), `README.md`.
- AI intent mapping: `/grade` → designlang.grade; `/battle` → designlang.battle; `/dna` with `dna-corpus` → designlang.dna; the skill's `diff` and `history` → designlang.diff.
- Changes for coexistence (ADR-0017): invocation by `$ARGUMENTS` is replaced by the coordinator's step; follow-ups (`/battle`, `/remix`, `/pack`) are offered as outcomes; `/battle`'s "pure viral content" line is marketing and not carried. The corpus target is named before `dna-corpus` runs because its default replaces a file of the installed package (bin/design-extract.js, `dna-corpus -o`).
- Runtime dependencies: Node.js 20+ (nodejs.org), designlang 13.4.1 from npm via npx, Playwright's Chromium via `install-browser` or an installed Google Chrome. No credential. Hooks: none in the selection.
- Harmonized by: prompts/harmonizer.md (2026-12-06) — a new role: no capability scored or ranked a live site. Kept apart from `design-review`, which audits and fixes the user's HTML.
- Relations:
  - `design-review` (beside): a grade scores a live site's system without fixing it; design review audits and fixes an HTML design. Both can run in one task (grade, then review the user's pages); no data flow.
  - `site-design-derivation` (same source, complementary): the source pairs battles with remixes and grades a recoloured site; derivation first, then assessment.
  - `site-design-extraction` (same source): reads the recorded URL; each command extracts again by itself.
  - Evidence: `commands/grade.md`, `commands/battle.md`, `commands/dna.md`, `skills/extract-design/SKILL.md` and `bin/design-extract.js` at the pin, read against the neighbours' bodies on 2026-12-06.
