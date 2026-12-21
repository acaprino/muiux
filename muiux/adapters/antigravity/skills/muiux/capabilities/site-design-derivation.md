---
id: site-design-derivation
role: site-design-derivation
when: —
after: []
outputs: ["derived_site_design"]
checks: ["inputs_complete_before_run", "run_succeeded_or_reported", "remix_files_named", "swap_summary_reported", "pair_axes_reported", "outputs_kept_out_of_project_files"]
intent_checks: {"designlang.remix": ["inputs_complete_before_run", "run_succeeded_or_reported", "remix_files_named", "outputs_kept_out_of_project_files"], "designlang.theme-swap": ["inputs_complete_before_run", "run_succeeded_or_reported", "swap_summary_reported", "outputs_kept_out_of_project_files"], "designlang.pair": ["inputs_complete_before_run", "run_succeeded_or_reported", "pair_axes_reported", "outputs_kept_out_of_project_files"]}
intents: [{"id": "designlang.remix", "description": "Restyle a live site's page shape in another design vocabulary with designlang (brutalist, swiss, art-deco, cyberpunk, soft-ui, editorial), one at a time or all six as standalone HTML files with a comparison index.", "excludes": ["Several new variations of the user's own screen, component or flow are design options; a new look for an unbranded product is aesthetic direction."]}, {"id": "designlang.theme-swap", "description": "Recolour a live site's extracted design around a new brand primary hex with designlang's OKLCH hue rotation, keeping neutrals, type, spacing and motion, with a side-by-side HTML preview, a change table and recoloured DTCG tokens.", "excludes": ["Measuring and critiquing a palette or a visual's colour is colour critique.", "Choosing the user's own brand colours is brand identity or aesthetic direction."]}, {"id": "designlang.pair", "description": "Fuse two live sites into one hybrid identity with designlang, choosing which site gives colour, typography, spacing, shape, motion, voice and components (default: the first site's visuals with the second's type, voice and components), as an editorial pair card with an optional brand book of the result.", "excludes": ["A graded head-to-head comparison of two sites is site design assessment."]}]
tools: [{"name": "designlang-cli", "purpose": "Run npx designlang@13.4.1 remix <url>, theme-swap <url> --primary <hex> or pair <urlA> <urlB>. Headless Chromium loads each named URL (pair loads both in parallel). Writes into --out (default ./design-extract-output), replacing same-named files: remix *-remix.<vocab>.html and, with --all, six files and a *-remix-index.html; theme-swap *.themeswap.html, .md, .json and .tokens.json; pair *-x-*.pair.html, .md, .json and with --brand .pair.brand.html. --open opens the default browser. npx fetches designlang from npm; install-browser downloads Playwright's Chromium.", "required": true}, {"name": "file-access", "purpose": "Read the generated Markdown and index files to report them.", "required": true}]
hooks: []
conflicts: []
reads: ["site_design_language"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Site Design Derivation (designlang remix, theme swap, pair)

Makes new design studies out of existing sites: the same page in another vocabulary, the same system in another brand colour, or two sites fused axis by axis. `<DL>` below stands for `<package_root>/scripts/designlang`; the commands are `<DL>/commands/remix.md`, `<DL>/commands/theme-swap.md` and `<DL>/commands/pair.md`. The pinned CLI wins where a command file differs from it.

## Behavior

1. **Runtime.** Node.js 20 or later (`node --version`; install from nodejs.org). Run `npx designlang@13.4.1 …`: npx fetches the package from npm on first use. The browser is Playwright's Chromium, downloaded by `npx designlang@13.4.1 install-browser` (`--with-deps` adds the Linux system libraries); without it designlang falls back to an installed Google Chrome. `npx designlang@13.4.1 doctor` checks the install. Before installing, say in one line what goes where.
2. **Remix (designlang.remix).** Without a URL, ask for one and offer the six vocabularies: brutalist (raw, blocky, monospace, no shadows), swiss (clean grid, sans, minimal palette), art-deco (geometric, gold accents, serif display), cyberpunk (neon, dark, glowing CTAs), soft-ui (pastel, soft shadows, generous radii), editorial (newspaper feel, serif, narrow columns). With a URL and a vocabulary: `npx designlang@13.4.1 remix <url> --as <id>`; with only a URL, `--all`, so the user sees every variant side by side (six HTML files and a comparison index). `--list` prints the vocabularies; `-n`, `--open`. Read the comparison index (`*-remix-index.html`) or `*-remix.<vocab>.html`, tell the user which file to open and offer `--open`.
3. **Theme swap (designlang.theme-swap).** It needs a URL and a target primary: ask for the missing piece. `npx designlang@13.4.1 theme-swap <url> --primary "<hex>"` (`--from <hex>` overrides the auto-detected source primary when the extractor misclassifies, for example a neutral promoted by usage count; `--format html|md|json|tokens|all`, default all; `-n`; `--open`). It writes `*.themeswap.html` (the side-by-side preview to open), `*.themeswap.md`, `*.themeswap.json` and `*.themeswap.tokens.json` (recoloured DTCG tokens). Read the Markdown: from → to, the hue shift and the count of changed colours; give the verdict line ("X colours changed, neutrals preserved, type/spacing/motion untouched"), offer the preview, and point to the recoloured tokens as drop-ins for an existing Tailwind or shadcn project.
4. **Pair (designlang.pair).** It needs two URLs: ask for the second when missing. `npx designlang@13.4.1 pair <urlA> <urlB>` takes A's colour, spacing, shape and motion and B's typography, voice and components; override any axis with `--colors-from`, `--typography-from`, `--spacing-from`, `--shape-from`, `--motion-from`, `--voice-from` or `--components-from` `a|b`. `--brand` adds a brand-guidelines book of the fused identity; `--format html|md|json|all`, `-n`, `--open`. It writes `*-x-*.pair.html` (cover, axis matrix, fused specimen), `.pair.md` and `.pair.json`. Read the Markdown: which axis came from which site; highlight the most distinctive crossover (the fused specimen quotes a real headline from the site that gave the voice); offer to open the card.

## Output handoff

Resolve `<package_root>` with the `package_root` returned beside these instructions, never against the consumer project. `derived_site_design` is {"kind":"remix|theme-swap|pair","sources":["..."],"settings":{},"files":["..."],"open":"...","summary":"..."}; `settings` holds the vocabulary, the primary hex or the axis split used. Return it as a JSON string. For mapped work submit it with the coordinator's `step` or `record`, `map_id` and `capability`. Read optional prior values from `recorded_outputs`. Only the coordinator writes `<state_dir>/map.md` and `<state_dir>/state.json`.

## Specifics

- **Output folder.** Never the project root; a rerun replaces same-named files, so give `-n` or a new `--out` to keep an earlier result.
- **What leaves the machine.** The browser loads each named site; nothing else is sent by these commands.
- **A study, not the product's look.** A remix, a swap or a pair derives from other sites. When the user adopts one for their own product, the look is recorded by visual direction, aesthetic direction or the design file in their own steps; this step writes no project file.

## Checks

- **inputs_complete_before_run** — the run had what its command needs (a URL with a vocabulary or `--all`; a URL and a primary hex; two URLs), and a missing piece was asked for, not guessed.
- **run_succeeded_or_reported** — the command finished and its files exist, or its error is reported with the command that failed.
- **remix_files_named** — the file to open (the index or the single vocabulary) and the vocabularies produced are named.
- **swap_summary_reported** — from → to, the hue shift, the count of changed colours and what stayed untouched are reported from `*.themeswap.md`.
- **pair_axes_reported** — the source of each axis and the most distinctive crossover are reported from the pair Markdown.
- **outputs_kept_out_of_project_files** — no project file was written or replaced.

## Sources

- Source: designlang (Manavarya09/design-extract, MIT, release v13.4.1, commit 189d5ea0aed63977f4e6d9495b9d9cf4524fae49, pin `release`). Packaged: `commands/remix.md`, `commands/theme-swap.md`, `commands/pair.md`. Read at intake and not packaged: `bin/design-extract.js` (options and defaults), `README.md`.
- AI intent mapping: `/remix` → designlang.remix; `/theme-swap` → designlang.theme-swap; `/pair` → designlang.pair.
- CLI over guides: `/pair`'s example `--type-from a` is `--typography-from` in the pinned CLI. `remix` without `--as` or `--all` uses brutalist in the CLI; `/remix`'s own rule (only a URL: `--all`) is followed.
- Changes for coexistence (ADR-0017): `$ARGUMENTS` invocation is replaced by the coordinator's step; the commands' pairings (`/battle`, `/pack`, `/grade`, `/brand`) are offered as outcomes. Adopting a study as the product's look stays with the capabilities that record a look (one owner of `palette`, `aesthetic_direction` and `DESIGN.md`).
- Runtime dependencies: Node.js 20+ (nodejs.org), designlang 13.4.1 from npm via npx, Playwright's Chromium via `install-browser` or an installed Google Chrome. No credential. Hooks: none in the selection.
- Harmonized by: prompts/harmonizer.md (2026-12-06) — a new role: deriving studies from live sites. Distinct from `design-options`, which varies the user's own screen.
- Relations:
  - `design-options` (beside): both produce alternative looks; this one restyles or fuses existing live sites with fixed vocabularies and axes, that one varies the user's own screen, component or flow.
  - `color-critique` (complementary, not wired): it measures and judges a theme swap's preview as any visual the user points at; order the swap, then the critique.
  - `site-design-assessment` (same source, complementary): a remix or a swap can then be graded or battled.
  - Evidence: `commands/remix.md`, `commands/theme-swap.md`, `commands/pair.md` and `bin/design-extract.js` at the pin, read against the neighbours' bodies on 2026-12-06.
