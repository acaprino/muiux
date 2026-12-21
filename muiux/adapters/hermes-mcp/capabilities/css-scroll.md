---
id: css-scroll
role: scroll-code
tools: [{"name":"file-access","purpose":"Inspect and patch the target CSS/components.","required":true},{"name":"browser","purpose":"Verify browser support, timelines, sticky behavior and reduced motion.","required":true}]
hooks: []
conflicts: ["gsap-scrolltrigger"]
reads: ["motion-spec", "reduced-motion"]
when: stack:css-only
intents: [{"id":"ui.scroll-animation","description":"Implement scroll-linked animation, scrub, pinning, parallax or horizontal scroll sections in code, from a behavior the user states or a recorded motion specification.","excludes":["Motion-only specifications and ordinary hover transitions do not require scroll code.","An empty package manifest is not a CSS-only requirement.","Animation inside an interactive explainer is part of its own canvas figures."]}]
after: []
outputs: ["code-patch", "scroll-verified"]
checks: ["scroll_timeline_accurate", "pin_stable_css", "unsupported_browsers_static", "reduced_motion_disables_animation", "no_js_required"]
check_conditions: {"pin_stable_css": "The requested scroll behavior uses a sticky element for pinning. A reveal or progress animation with no pinned element does not have a pin to test."}
---
<!-- Modified by Mukade; see LICENSES and NOTICE.md. -->

# CSS Scroll Animation (No-JS Variant)

Implements scroll-driven animation in pure CSS with scroll and view timelines, for projects that require no JavaScript animation library. It builds the behavior the user stated, or the scroll rows of a recorded `motion-spec`.

## Behavior

Modern Web Guidance supplies CSS timeline techniques. The recorded motion specification and motion-design limits in Specifics govern choreography. The relevant packaged original wins within its scope, subject to the coexistence decisions below.

Resolve `$MW` from the returned `package_root` as `<package_root>/scripts/modern-web-guidance/guides`. Open only the relevant local sections below. Ignore installation and retrieval commands in examples. Check dated support advice against project targets and current MDN or Baseline data. Keep a working base path if support is uncertain. Use experimental APIs only by explicit opt-in.

Before writing CSS open `$MW/ui-behaviors/scroll-entry-exit-effects.md` for reveals, `$MW/ui-atoms/scroll-progress-indicator.md` for a progress indicator or `$MW/ui-behaviors/parallax-scroll-effects.md` for depth. For a named view timeline outside its ancestor chain, scope it at a common ancestor. Use explicit layer offsets if sibling functions are unavailable. Keep essential information available without animation.

1. **Read the behavior.** If `recorded_outputs` (or `<state_dir>/map.md ## Outputs`) holds `motion-spec` and `reduced-motion`, implement their scroll-linked rows. Otherwise implement the behavior the user stated. Do not invent a choreography the user did not ask for.
2. **Check support** for `animation-timeline` in the project's target browsers against current MDN or caniuse data; do not rely on remembered version numbers.
3. **Write the CSS.** Declare `animation-timeline` and `animation-range` after any `animation` shorthand so it cannot reset them. Prefer transform and opacity. Check the actual scroll container and axis.
   - A `@keyframes` rule for each scroll-linked element.
   - `animation-timeline: scroll(...)` for progress through a scroll container, or `view()` for an element crossing the viewport; `animation-range` limits the active part of the scroll.
   - Timing function from the motion specification; linear only where the progress must track the scroll position one to one.
   - Pin-like behavior with `position: sticky` on a wrapper whose height sets the scroll range. True pinning with spacing needs JavaScript and is outside this variant.
4. **Fallback.** Start with visible content at rest. Gate only the enhancement with the actual features used, such as `@supports (animation-timeline: scroll())` for scroll progress or `@supports ((animation-timeline: view()) and (animation-range: entry))` for a ranged reveal. Disable the effect if its required subset is unavailable.
5. **Reduced motion.** Under `@media (prefers-reduced-motion: reduce)` remove the scroll-driven animations (`animation: none`) and apply the recorded `reduced-motion` alternative.
6. **Verify** in a supporting browser and one without support, then with reduced motion on.
7. **Record** for the handoff below:
   - `code-patch`: the CSS and component files changed and a short diff summary.
   - `scroll-verified`: what was checked in which browsers, or not-tested with the reason.

## Output handoff

Return every required output key as a JSON string. For a mapped step, submit them through the coordinator's `record` command with the step's `map_id` and `capability`. Read earlier outputs from the step's `recorded_outputs` or `<state_dir>/map.md` only. Do not edit `<state_dir>/map.md` or `<state_dir>/state.json`; the coordinator is their only writer.

Expected JSON shapes: `code-patch` `{"files_changed": ["..."], "timelines": ["..."]}`, `scroll-verified` `{"reduced_motion": true, "fallbacks": "..."}`.

## Specifics

- The host AI selects this variant only for an explicit CSS-only constraint (`stack:css-only`), even when GSAP is installed; Python never substitutes another variant.
- The result is CSS only: no runtime dependency and no bundle-size change.
- Limits from motion-design, also without a recorded specification:
  - Scroll-driven parallax: total displacement under 100px, avoid it on mobile, never parallax text. Open `<package_root>/scripts/motion-design/patterns/ambient-continuous.md`, `## Parallax`, when the task builds parallax layers, for their speed ratios.
  - Under `prefers-reduced-motion` parallax becomes static positioning. Open `<package_root>/scripts/motion-design/director/context-adaptation.md`, `### prefers-reduced-motion`, when no `reduced-motion` output is recorded, for the alternative of each other kind of motion.
  - Never linear for spatial movement, linear only for spinners and progress bars (`## Quality Rules` of `<package_root>/scripts/motion-design/SKILL.source.md`), applied here with the exception of step 3.

## Checks

- **scroll_timeline_accurate**: in a supporting browser the animation progress follows the declared scroll or view range. Confirm progress follows the intended scroller after shorthand expansion.
- **pin_stable_css**: sticky elements stay in place through their range with no layout jump.
- **unsupported_browsers_static**: in a browser without `animation-timeline` support the page shows a usable static state.
- **reduced_motion_disables_animation**: under `prefers-reduced-motion: reduce` no scroll-driven animation runs.
- **no_js_required**: no JavaScript is added for the animated elements.

## Sources

- The original CSS-only alternative to GSAP (ADR-0002) now uses the selected scroll timeline, progress and parallax guides. Keep the existing stack selection and no-JavaScript contract.
- Source: motion-design (LottieFiles/motion-design-skill@d77a9fc8) — only the limits in Specifics: `patterns/ambient-continuous.md` (scroll-driven displacement, mobile, text parallax), `director/context-adaptation.md` (parallax on mobile and under reduced motion) and `SKILL.md` Quality Rules (linear only for spinners and progress bars), packaged under `<package_root>/scripts/motion-design/`. It does not describe `animation-timeline` or any CSS method.
- Changes for coexistence (ADR-0017):
  - The source allows linear "only for spinners, progress bars"; step 3 also allows it where progress must track the scroll position one to one. motion-design does not address timing on a scroll timeline, and the source of the other `scroll-code` variant (gsap-scrolltrigger) requires `ease: "none"` on a horizontal-scroll tween because any other ease "breaks the 1:1 scroll-to-position mapping": this method follows the one-to-one mapping there and the motion-design rule everywhere else.
  - The rest of motion-design (personality, durations, choreography, the three motion layers) is not applied here: `motion-principles` is the one owner of `motion-spec`, and a recorded `motion-spec` and `reduced-motion` are implemented as recorded.
  - Check scope (2026-11-20): `pin_stable_css` is conditional on the requested behavior actually using sticky pinning; no pin is added merely to satisfy a check.
- Runtime dependency: none.
- Hooks: none.
- Harmonized by: prompts/harmonizer.md (2026-11-10 re-harmonization) — no prerequisite, as for the GSAP variant. The earlier browser version list and easing curves were not source-grounded and are replaced by a live support check and the motion specification.
- Relations:
  - `gsap-scrolltrigger` (symmetric, stack variants of one outcome): `conflicts`.
  - `scroll-storytelling` (symmetric, exclusive engine): declared in that capability's `conflicts`.
  - `scroll-checkpoint-audit` (complementary, downstream): it reads `code-patch` and `scroll-verified`.
  - `motion-principles` (complementary, upstream): `reads`.
  - Evidence: the `Source:` and `Harmonized by:` records of this section and of each neighbour named here, with the bodies' boundary lines; the study of 2026-11-29 read every pair of sources from those records and reopened source files only where Antigravity or a new link touched them.

- Source: modern-web-guidance (GoogleChrome/modern-web-guidance@583b65a74d801452949eee62242c1e432b804b1e, release v1.0.4). [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance/tree/583b65a74d801452949eee62242c1e432b804b1e/skills/modern-web-guidance/guides) by GoogleChrome and contributors. Local guides reproduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), code under Apache-2.0. Original credits including MDN and standards bodies in `<package_root>/scripts/modern-web-guidance/README.md`, License. This workflow adapts the method and keeps the original guide files intact.
- Relations: The three guides supply the CSS-only implementation of ui.scroll-animation. Keep GSAP as the other stack variant and pass browser results on to scroll-checkpoint-audit.
- Changes for coexistence (ADR-0017): these references supplement the named step on demand. Existing modes, tokens, visual hierarchy and motion constraints win. No new trigger, CLI, external requests for guide content or session policy.
