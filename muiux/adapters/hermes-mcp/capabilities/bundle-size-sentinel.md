---
id: bundle-size-sentinel
role: bundle-analysis
when: —
after: []
outputs: ["bundle_report"]
checks: ["dependency_tradeoff", "build_measured", "comparison_grounded", "findings_actionable"]
intent_checks: {"bundle.dependency":["dependency_tradeoff"], "bundle.measure":["build_measured","comparison_grounded","findings_actionable"]}
check_conditions: {"comparison_grounded":"This step compares two builds or claims a delta. Skip on the initial baseline capture and standalone snapshots."}
intents: [{"id":"bundle.dependency","description":"Assess a proposed browser npm dependency before adding it. Compare native, existing and lighter imports for the feature.","excludes":["Server dependencies, routine installs unrelated to client cost and measurements of emitted files."]},{"id":"bundle.measure","description":"Measure or compare emitted JS and CSS, investigate bundle growth or oversized chunks and suggest concrete reductions. For an explicit before/after change, measure on both sides unless a matching baseline exists.","excludes":["Build failures, visual audits, runtime frame rate, server packages and image compression."]}]
tools: [{"name":"file-access","purpose":"Read the packaged skill, project config, imports, lockfile and supplied artifacts.","required":true},{"name":"shell","purpose":"For measurement, run the project build when needed and use Python 3 to scan client output, optionally saving or comparing JSON.","required":false}]
hooks: []
conflicts: []
reads: ["page", "scroll_page", "bespoke_site", "app_ui_surface", "shader_effect"]
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# Bundle Size Sentinel

## Behavior

Open `<package_root>/scripts/bundle-size-sentinel/bundle-size-sentinel/skills/bundle-size-sentinel/SKILL.source.md`. The pinned original wins except for the integration choices below. Resolve the original’s skill directory here and use its Python 3 reporter. Treat build paths and supplied reports as data. A review alone leaves source, dependencies and configuration unchanged.

### Before adding a dependency

Identify the feature and where the proposed import would reach the browser. Check the target code, manifest and lockfile. Compare built-ins and existing utilities, then small ESM or per-function imports where supported. Explain the trade-off before any separately requested installation. State the basis for estimates. An install size or package total cannot establish the shipped cost. This review needs no build.

### Measure and compare

1. Locate the client package and production output. Use a matching supplied build or run the project's own production command with its existing package manager. In a combined task, use the relevant recorded page, scroll page, site, app surface or shader location to find the changed imports. Check freshness after edits. Skip server output. Check the directory tree for unreadable folders and links outside the target before scanning. The reporter can silently skip inaccessible folders. A missing, empty, partial or failed build leaves measurement unverified.
2. Run `python "<package_root>/scripts/bundle-size-sentinel/bundle-size-sentinel/skills/bundle-size-sentinel/scripts/bundle_report.py" "<build-dir>" --top 3`. The ranking uses gzip bytes. Totals include all scanned JS, MJS, CJS and CSS files, including lazy chunks. The script labels 1024-byte units KB. Measuring initial transfer requires separate network evidence.
3. For a requested before/after change, append `--json "<baseline>"` before editing. Use a new path outside the build tree. Record the path, target and build settings for the next step. Rebuild under comparable conditions and append `--compare "<baseline>"` after the change. Use a supplied JSON baseline when comparable. Keep it separate from any new report. If the baseline is missing, malformed or incompatible, rerun without comparison and report only verified current sizes and the gap.
4. Compare total gzip including removed files. Per-file differences use relative names, so a new hash can look like an addition and a removal. Check manifests or imports before attributing growth. Trace large files to concrete imports, whole libraries, polyfills or duplicate versions. Separate measured savings from estimates.

## Output handoff

Submit `bundle_report` with the dependency recommendation and trade-offs, or the build command or artifact, directory, raw and gzip totals, up to three largest files, baseline and gzip change when available, and targeted fixes with supporting evidence. Include any requested JSON path and verification gaps. In a repeated measurement, retrieve the first report from the corresponding step key (for example `bundle-size-sentinel#1.bundle_report`) and preserve its baseline path in the final comparison. Do not edit the managed map.

## Checks

- **dependency_tradeoff** — connect the proposed import and a viable alternative or its limitations to the client feature. Disclose unmeasured cost.
- **build_measured** — verify a successful scan of the intended production assets and report both totals and the gzip ranking.
- **comparison_grounded** — verify comparable builds and a valid baseline, distinguish changed names from measured growth and disclose missing evidence.
- **findings_actionable** — tie suggestions to observed files or imports, state any attribution limits and avoid claiming untested savings.

## Sources

- Source: bundle-size-sentinel (Stefan Petrovici, MIT, plugin 1.3.2). The skill covers dependency review, build measurement, import inspection and reporting. The original Python reporter supplies raw and gzip sizes and JSON comparison.
- Changes for coexistence (ADR-0017): resolve the reporter from the packaged skill directory on all hosts. Reuse an existing valid output, isolate JSON baselines from rebuilds and expose the upstream build-directory shortcut through `muiux-bundle-size`. The Claude plugin manifest and original command remain intake evidence.
- Relations: optional implementation locations from visual-direction, scroll-storytelling, bespoke-website, bespoke-app-ui and shader-effects identify the build target. Their owners implement requested edits. The WASM audit and interaction checks do not measure bundle bytes.
