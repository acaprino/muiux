---
id: site-design-handoff
role: site-design-handoff
when: —
after: []
outputs: ["site_design_handoff"]
checks: ["run_succeeded_or_reported", "pack_contents_reported", "book_headline_reported", "studio_url_handed_over", "outputs_kept_out_of_project_files"]
intent_checks: {"designlang.pack": ["run_succeeded_or_reported", "pack_contents_reported", "outputs_kept_out_of_project_files"], "designlang.brand-book": ["run_succeeded_or_reported", "book_headline_reported", "outputs_kept_out_of_project_files"], "designlang.studio": ["run_succeeded_or_reported", "studio_url_handed_over"]}
needs: [{"capability": "site-design-extraction", "label": "no extraction to open", "when": "The studio is asked for, no site_design_language is recorded, and the folder it would read holds no *-design-tokens.json yet.", "reason": "The studio edits the latest extraction; commands/studio.md says to run an extraction first when there is none."}]
intents: [{"id": "designlang.pack", "description": "Bundle everything designlang extracts from a live URL into one design-system folder ready to zip: DTCG, Tailwind, CSS and Figma variables, motion, typed React component stubs, a runnable Storybook, an HTML or full Next.js starter, AI site-builder prompts and voice notes, with a README and a provenance licence.", "excludes": ["Measuring a page or a site without bundling it is site design extraction.", "Turning the bundle into the product's components or code is an engineering change."]}, {"id": "designlang.brand-book", "description": "Write a print-ready editorial brand-guidelines book of what a live URL shows (essence and archetype, logo, colour, type, spacing, shape, icons, motion, components, voice, accessibility, tokens, how to use) as one HTML file with Markdown and JSON, optionally a PDF.", "excludes": ["Defining or updating the user's own brand voice, messaging and guidelines (docs/brand-guidelines.md), or auditing assets against them, is brand identity.", "The project's DESIGN.md is the design file."]}, {"id": "designlang.studio", "description": "Open designlang's local studio over the latest extraction to edit tokens live on a wall of real components and a rebuilt page, toggle a generated dark mode, inspect motion, and export DTCG, CSS variables or Tailwind, or a link that encodes the edits.", "excludes": ["Exporting the tokens of the project's DESIGN.md is design file integration.", "Live tweak controls added to an HTML design are design options."]}]
tools: [{"name": "designlang-cli", "purpose": "Run npx designlang@13.4.1 pack <url>, brand <url> or studio. pack and brand load the URL in headless Chromium. pack writes the folder ./<host>-design-system (or --out), replacing its files on a rerun; --with-clone puts a full Next.js clone in it as the starter. brand writes <prefix>.brand.html, .brand.md and .brand.json, with --pdf a PDF, into --out (default ./design-extract-output), replacing same-named files. studio reads the newest *-design-tokens.json of --dir (default ./design-extract-output) and serves the editor on port 4837 (--port) on every network interface of the machine until it is stopped; it opens the default browser unless --no-open, and its exports are downloads the user starts. --open on pack and brand opens the default browser. npx fetches designlang from npm; install-browser downloads Playwright's Chromium.", "required": true}, {"name": "file-access", "purpose": "Read the pack's README.md and the book's *.brand.md to report them.", "required": true}]
hooks: []
conflicts: []
reads: ["site_design_language"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Site Design Hand-off (designlang pack, brand book, studio)

Turns a measured site into something to hand over: a developer bundle, an editorial brand book, or a live token editor. `<DL>` below stands for `<package_root>/scripts/designlang`; the commands are `<DL>/commands/pack.md`, `<DL>/commands/brand.md` and `<DL>/commands/studio.md`. The pinned CLI wins where a command file differs from it.

## Behavior

1. **Runtime.** Node.js 20 or later (`node --version`; install from nodejs.org). Run `npx designlang@13.4.1 …`: npx fetches the package from npm on first use. The browser is Playwright's Chromium, downloaded by `npx designlang@13.4.1 install-browser` (`--with-deps` adds the Linux system libraries); without it designlang falls back to an installed Google Chrome. `npx designlang@13.4.1 doctor` checks the install. Before installing, say in one line what goes where.
2. **Pack (designlang.pack).** Without a URL, ask. `npx designlang@13.4.1 pack <url>` runs the full extraction once and writes every emitter's output into one layered folder (default `./<host>-design-system/`): `README.md` ("Built from <host>", grade, at a glance), `LICENSE.txt` (provenance and usage guidance), `tokens/` (DTCG, Tailwind, CSS and Figma variables, motion, theme.js), `components/` (typed React stubs, anatomy.tsx), `storybook/`, `starter/` (minimal HTML wired to `tokens/variables.css`), `prompts/` (v0, Lovable, Cursor, Claude Artifacts and named recipes), `extras/` (voice.json, prompt-pack.md). `--with-clone` swaps the starter for the full Next.js clone: slower, only when the user wants a runnable app. Surface the headline (files, KB, folder), read the generated `README.md` and say what is inside; suggest zipping the folder, running its Storybook (`npm install` then `npm run storybook` in `storybook/`), or copying `tokens/tailwind.config.js` into a project.
3. **Brand book (designlang.brand-book).** Without a URL, ask. `npx designlang@13.4.1 brand <url>` writes `*.brand.html` (the self-contained, print-ready book with table of contents and dark-mode toggle), `*.brand.md` (a terse summary, good for diffing snapshots) and `*.brand.json`. Options: `--format html|md|json|all` (default all), `-n <name>`, `--pdf` with `--paper a4|letter|tabloid`, `--landscape`, `--no-print-background`, `--attach-tokens`. Its 14 chapters, from 00 Essence to 13 How to use, are listed in `<DL>/commands/brand.md`, `## What's in the book`. Read `*.brand.md`, report host, page intent, material language, tone, palette size, type families and WCAG score, then the headline (tokens, fonts, grade), and offer to open the book (`--open`). Suggest a pack for files to drop into a project, a grade for the audit, a theme swap for the same system in the user's colour.
4. **Studio (designlang.studio).** `npx designlang@13.4.1 studio` (`--dir <dir>`, default `./design-extract-output`; `--port <n>`, default 4837; `--prefix <name>`, default the newest `*-design-tokens.json`; `--no-open`). With no extraction there, extract first. Start it in the background: it serves until stopped (Ctrl+C), so do not block on it. Give the user the printed URL and let them drive: editing a token restyles the component wall and the rebuilt page; the Motion tab shows easing curves and choreography; export gives DTCG, CSS variables and a Tailwind theme, or copies a link that encodes the edits.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. `site_design_handoff` is {"kind":"pack|brand-book|studio","url":"...","path":"...","files":["..."],"headline":"...","studio_url":"...","notes":[]}; `studio_url` is null except for the studio. Return it as a JSON string. For mapped work submit it with the coordinator's `step` or `record`, `map_id` and `capability`. Read optional prior values (the extraction's folder and prefix) from `recorded_outputs`. Only the coordinator writes `<state_dir>/map.md` and `<state_dir>/state.json`.

## Specifics

- **Output folders.** Keep them on folders of their own, never the project root. A rerun of pack or brand replaces its earlier files: give a new `--out` or `-n` to keep an earlier one. The pack's starter, Storybook and prompts are files to hand over; this step does not install or run them inside the user's project.
- **The book measures, it does not decide.** Essence, archetype (one of 12, with confidence) and the four-axis meter are the CLI's reading of extracted signals. The user's own brand guidelines are written by brand identity, which can take the book of the user's own site as evidence.
- **The studio is a local server.** It listens on every network interface of the machine at its port while it runs: say so when handing over the URL, and stop it when the user is done.

## Checks

- **run_succeeded_or_reported** — the command finished (for the studio: started and printed its URL), or its error is reported with the command that failed.
- **pack_contents_reported** — the pack's file count, size, folder and the contents named by its generated `README.md` are reported.
- **book_headline_reported** — host, page intent, material language, tone, palette size, type families and WCAG score are reported from `*.brand.md`, with the paths of the files written.
- **studio_url_handed_over** — the studio's URL and the folder and prefix it reads are given to the user, and the session went on without waiting on the server.
- **outputs_kept_out_of_project_files** — the output folder is not the project root, and no project file was written or replaced.

## Sources

- Source: designlang (Manavarya09/design-extract, MIT, release v13.4.1, commit 189d5ea0aed63977f4e6d9495b9d9cf4524fae49, pin `release`). Packaged: `commands/pack.md`, `commands/brand.md`, `commands/studio.md`. Read at intake and not packaged: `bin/design-extract.js` (pack, brand and studio options and defaults), `src/studio.js` (`server.listen(port)` with no host: every interface), `README.md`.
- AI intent mapping: `/pack` → designlang.pack; `/brand` → designlang.brand-book; `/studio` → designlang.studio.
- CLI over guides: `/brand`'s flag table omits `--pdf`, `--paper`, `--landscape`, `--no-print-background` and `--attach-tokens`, which the pinned CLI has; `/studio` omits `--prefix` and `--no-open`.
- Changes for coexistence (ADR-0017): the commands' `$ARGUMENTS` invocation is replaced by the coordinator's step; follow-ups to `/grade`, `/pack`, `/theme-swap`, `/remix` are offered as outcomes. The book's brand calls are kept as the CLI's reading and the user's guidelines stay with `brand-identity` (one owner of `docs/brand-guidelines.md`).
- Runtime dependencies: Node.js 20+ (nodejs.org), designlang 13.4.1 from npm via npx, Playwright's Chromium via `install-browser` or an installed Google Chrome. No credential. Hooks: none in the selection.
- Harmonized by: prompts/harmonizer.md (2026-12-06) — a new role: packaging a measured site for others. `needs` carries `/studio`'s own rule that an extraction must exist first.
- Relations:
  - `site-design-extraction` (dependent for the studio): `needs`, only when no extraction exists; pack and brand extract by themselves.
  - `brand-identity` (complementary, upstream evidence): it `reads` `site_design_handoff`; the book of the user's own site informs the guidelines it writes, as proposals to confirm. Order the book, then brand identity; neither writes the other's output.
  - `design-file-integration` (beside): both export DTCG, CSS or Tailwind tokens; the studio's source is a measured site, integration's is the project's `DESIGN.md`.
  - Evidence: `commands/pack.md`, `commands/brand.md`, `commands/studio.md` and `bin/design-extract.js` at the pin, read against the neighbours' bodies on 2026-12-06.
