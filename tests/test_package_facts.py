"""Facts of the real MUIUX package (Design, UX, UI, layout, polish, motion, scroll, DESIGN.md)."""
import json
import re
import shutil
from pathlib import Path

import pytest

from muro import RouterRow, parse_capabilities, parse_router, validate_capabilities_and_router
from muro.adapters import _skill
from muro.delivery import validate_delivery
from muro.entries import validate_entries
from muro.runtime import Coordinator
from routing_helpers import ROOT, copy_delivery, copy_prompts, proposed
from test_audit_host import INLINE_LIMIT, run

from project_dir import PACKAGE as MUIUX  # the project file, unpacked
PACKAGE = MUIUX


def frontmatter_description(text):
    front = text.split("---")[1]
    raw = next(line for line in front.splitlines() if line.startswith("description:")).split(":", 1)[1].strip()
    return json.loads(raw) if raw.startswith('"') else raw


def test_muiux_records_a_decision_for_every_source_and_carries_no_session_policy():
    manifest = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))
    document = json.loads((MUIUX / "delivery.json").read_text(encoding="utf-8"))
    capabilities = parse_capabilities(MUIUX / "capabilities")
    assert validate_delivery(document, capabilities, {s["id"] for s in manifest["sources"]}) == []
    inputs = set(document["custom_instructions"]["files"])
    assert {d["source"] for d in document["decisions"]} == {s["id"] for s in manifest["sources"]} | inputs
    assert {d["form"] for d in document["decisions"] if d["source"] in inputs} == {"capability"}
    assert "always_on" not in document


def test_muiux_entries_cover_everything_its_intake_absorbed():
    caps = parse_capabilities(MUIUX / "capabilities")
    plugin = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))["plugin"]
    data = json.loads((MUIUX / "entries.json").read_text(encoding="utf-8"))
    assert set(data) == {"entries"} and validate_entries(data, caps, plugin) == []
    assert {c for e in data["entries"] for c in e["capabilities"]} == {c.id for c in caps}


def test_every_muiux_skill_description_is_a_loadable_yaml_scalar(tmp_path):
    caps = parse_capabilities(MUIUX / "capabilities")
    plugin = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))["plugin"]
    entries = json.loads((MUIUX / "entries.json").read_text(encoding="utf-8"))["entries"]
    for entry in [None, *entries]:
        front = _skill(plugin, "claude-code", capabilities=caps, entry=entry).split("---", 2)[1]
        value = next(l for l in front.splitlines() if l.startswith("description:"))[len("description: "):]
        assert value.startswith('"') or (": " not in value and " #" not in value and not value.endswith(":")), value


def test_muiux_entries_name_every_absorbed_original():
    manifest = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))
    entries = json.loads((MUIUX / "entries.json").read_text(encoding="utf-8"))["entries"]
    claimed = [name for item in entries for name in item.get("absorbs", [])]
    assert len(claimed) == len(set(claimed))
    assert set(manifest["plugin"]["replaces"]) == set(claimed)
    assert "make-a-deck" not in manifest["plugin"]["replaces"]
    caps = parse_capabilities(MUIUX / "capabilities")
    assert validate_entries({"entries": entries}, caps, manifest["plugin"]) == []


def test_the_built_skills_name_the_originals_and_keep_the_umbrella_text_whole(tmp_path):
    manifest = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))
    entries = json.loads((MUIUX / "entries.json").read_text(encoding="utf-8"))["entries"]
    caps = parse_capabilities(MUIUX / "capabilities")
    umbrella = frontmatter_description(_skill(manifest["plugin"], "claude-code", capabilities=caps, entries=entries))
    assert len(umbrella) <= 1024
    assert manifest["plugin"]["description"].removeprefix("Use when ").replace(":", ";").rstrip(".") in umbrella
    assert umbrella.endswith("Never invoke a skill it absorbs; its entries name them.")
    web = next(item for item in entries if item["name"] == "muiux-web-design")
    text = _skill(manifest["plugin"], "claude-code", capabilities=caps, entry=web, entries=entries)
    description = frontmatter_description(text)
    assert description.startswith(web["description"])
    assert "ui-ux-pro-max" in description and "also when the user names one of them" in description
    assert len(description) <= 1024
    assert re.search(r"^user-invocable: false$", text, re.M)


def test_repository_capabilities_and_router_are_valid():
    from muro import parse_capability
    capabilities = [parse_capability(f) for f in sorted((PACKAGE / "capabilities").glob("*.md"))]
    text = (PACKAGE / "ROUTER.md").read_text(encoding="utf-8")
    router_rows = []
    for ln in text.splitlines():
        ln = ln.strip()
        if ln.startswith("|") and ln.endswith("|"):
            parts = [p.strip() for p in ln.split("|")[1:-1]]
            if all(all(c in "- " for c in p) for p in parts):
                continue
            if parts and parts[0].lower() == "id":
                continue
            if len(parts) >= 5:
                router_rows.append(RouterRow(
                    id=parts[0], role=parts[1], when=parts[2],
                    after=parts[3], outputs=parts[4], intents=parts[5]
                ))
    assert validate_capabilities_and_router(capabilities, router_rows) == []


def test_repository_capabilities_and_router_are_valid_through_muro_build():
    from muro_build import validate_capabilities_and_router
    assert validate_capabilities_and_router(PACKAGE / "capabilities", PACKAGE / "ROUTER.md") == []


def test_manifest_declares_a_mode_for_every_source():
    sources = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))["sources"]
    modes = {src["id"]: (src.get("pin"), src.get("release")) for src in sources}
    assert modes == {
        "ui-ux-pro-max": ("static", None),
        "zero-slop-design": ("release", "v0.2.1"),
        "claude-design-system-prompt": ("release", "v1-design-prompt"),
        "scrolltide-ai-studio": ("release", "v1.0.0"),
        "snapai": ("release", "v1.0.0"),
        "designlang": ("release", "v13.4.1"),
        "modern-web-guidance": ("release", "v1.0.4"),
        "shaders": ("release", "v5.0.1"),
        "bundle-size-sentinel": ("static", None),
        "motion-design": ("static", None),
        "gsap-scrolltrigger": ("static", None),
        "ai-design-skills": ("static", None),
        "better-layout": ("static", None),
        "better-ui": ("static", None),
        "charles-skills": ("static", None),
        "ux-flow-designer": ("static", None),
        "designtaste": ("static", None),
        "unparalleled": ("static", None),
    }


def test_the_guide_documents_at_least_ten_examples():
    examples = json.loads((PACKAGE / "guide-examples.json").read_text(encoding="utf-8"))["examples"]
    assert len(examples) >= 10


CAPS = {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}


def operative(name):
    return CAPS[name].body.split("## Sources")[0]


def test_rules_from_unpinned_taste_copy_are_gone():
    body = operative("visual-direction")
    for phrase in ("3 of 20", "no eyebrow labels", "No 01/02/03", "cream-and-terracotta",
                   "one motion accent per view", "honest code drawings"):
        assert phrase not in body, phrase
    assert "elayadesign/ai-design-skills@456d9e0d" in CAPS["visual-direction"].body


def test_taste_skill_is_removed_with_its_gate_and_its_hook():
    cap = CAPS["visual-direction"]
    assert cap.hooks == []
    body = operative("visual-direction")
    for phrase in ("taste-skill", "gate.mjs", "start.mjs", "<TS>"):
        assert phrase not in body, phrase
    assert "Owner decision of 2026-11-19: taste-skill is removed" in cap.body
    for section in ("B1 to B7", "B11. Tagline reveal section (mandatory)", "Geist, Manrope, Geist Mono, Poppins"):
        assert section in body, section
    manifest = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))
    assert "taste-skill" not in [source["id"] for source in manifest["sources"]]
    assert not {"taste-skill", "design-taste-frontend"} & set(manifest["plugin"]["replaces"])
    delivery = json.loads((PACKAGE / "delivery.json").read_text(encoding="utf-8"))
    assert "hooks" not in delivery
    assert "taste-skill" not in [decision["source"] for decision in delivery["decisions"]]


def test_gsap_capability_drops_claims_absent_from_its_only_selected_file():
    body = CAPS["gsap-scrolltrigger"].body
    assert "skills/gsap-scrolltrigger/references" not in body
    body = operative("gsap-scrolltrigger")
    for phrase in ("ScrollTrigger.kill()", "elastic.out", "within 2px", "nested scroll containers"):
        assert phrase not in body, phrase
    assert "never on a child tween" in body
    assert "never both on one trigger" in body
    assert "`npm install gsap`" in body
    assert "Never install it against a CSS-only constraint" in body


def test_motion_principles_uses_source_tables():
    body = operative("motion-principles")
    for phrase in ("spring-gentle", "ease-out-expo", "cinematic", "150–500ms"):
        assert phrase not in body, phrase
    assert "Default: Corporate for UI" in body
    assert "total stagger under 500ms" in body
    assert "Hover under 100ms" in body


def test_css_scroll_uses_the_pinned_web_guides_and_live_support_checks():
    body = CAPS["css-scroll"].body
    assert "Chromium 115" not in body
    source = next(s for s in json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))["sources"]
                  if s["id"] == "modern-web-guidance")
    assert (source["pin"], source["release"], source["commit"]) == (
        "release", "v1.0.4", "583b65a74d801452949eee62242c1e432b804b1e")
    assert source["commit"] in body and "animation-range: entry" in body
    for guide in ("ui-behaviors/scroll-entry-exit-effects", "ui-behaviors/parallax-scroll-effects",
                  "ui-atoms/scroll-progress-indicator"):
        assert f"{guide}.md" in body
        assert (PACKAGE / "release" / "muiux" / "scripts" / source["id"] / "guides" / f"{guide}.md").is_file()
    for phrase in ("Firefox 113", "Safari 16.4"):
        assert phrase not in body, phrase


def test_reads_declares_the_data_flow_of_the_package():
    assert CAPS["canvas-design"].reads == ["palette", "typography", "layout", "constraints", "offer", "page_outline",
                                           "aesthetic_direction", "design_tokens", "design_file"]
    assert CAPS["motion-principles"].reads == ["palette", "typography", "layout", "constraints", "aesthetic_direction", "design_file"]
    assert CAPS["gsap-scrolltrigger"].reads == CAPS["css-scroll"].reads == ["motion-spec", "reduced-motion"]
    assert all(cap.after == [] for cap in CAPS.values())
    assert validate_capabilities_and_router(list(CAPS.values()), parse_router(PACKAGE / "ROUTER.md")) == []


@pytest.fixture
def package(tmp_path):
    root = tmp_path / "package"
    root.mkdir()
    shutil.copytree(PACKAGE / "capabilities", root / "capabilities")
    shutil.copy2(PACKAGE / "ROUTER.md", root / "ROUTER.md")
    copy_prompts(root)
    copy_delivery(root, PACKAGE)
    return root


SCROLL_PAGE = ["visual-direction", "motion-principles", "gsap-scrolltrigger"]
PAGE_OUTPUTS = {"offer": "trial", "page_outline": "hero, proof, FAQ", "palette": "black", "typography": "Geist",
                "layout": "hero", "constraints": "no gradients", "page": "index.html"}


def test_landing_strategy_runs_before_motion_when_both_are_selected(package, tmp_path):
    coordinator = Coordinator(package, tmp_path / "consumer")
    result = proposed(coordinator, "Build a landing page with scroll animation", SCROLL_PAGE, {"stack:gsap"})
    assert result["mode"] == "confirm"
    step = coordinator.confirm(
        "Build a landing page with scroll animation", result["plan"], {"stack:gsap"})
    assert step["capability"] == "visual-direction"
    assert "offer" in step["required_outputs"]
    assert "page_outline" in step["required_outputs"]
    assert "one primary CTA, never competing CTAs above the fold" in step["instructions"]
    assert "Put proof directly beside the claim it supports" in step["instructions"]


def test_figma_task_uses_figma_capability_without_assuming_mcp(package, tmp_path):
    coordinator = Coordinator(package, tmp_path / "consumer")
    selected = ["visual-direction", "canvas-design"]
    result = proposed(coordinator, "Design a landing page in Figma", selected)
    assert result["plan"] == selected
    step = coordinator.confirm("Design a landing page in Figma", result["plan"])
    assert step["required_outputs"] == list(PAGE_OUTPUTS)
    nxt = Coordinator(package, tmp_path / "consumer").record(dict(PAGE_OUTPUTS), step["map_id"], step["capability"])
    assert nxt["capability"] == "canvas-design"
    assert "Figma MCP" in nxt["instructions"]
    assert "do not simulate" in nxt["instructions"]


def test_capabilities_reference_packaged_source_skills_by_their_packaged_name():
    caps = parse_capabilities(MUIUX / "capabilities")
    pattern = re.compile(r"<(?:package_root|[A-Z]{2})>[^\s`'\")]*SKILL\.md")
    for cap in caps:
        assert not pattern.search(cap.body), (cap.id, pattern.search(cap.body).group(0))
    body = next(c for c in caps if c.id == "visual-direction").body
    assert "<LP>/SKILL.source.md" in body
    assert "skills/landing-page-design/SKILL.md" in body


def test_the_website_step_is_declared_resumable_and_the_guidance_step_is_not():
    assert CAPS["visual-direction"].resumable is True and CAPS["design-guidance"].resumable is False


def test_the_manifest_declares_the_originals_the_package_replaces():
    from muro import validate_plugin_identity
    plugin = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))["plugin"]
    assert "figma-designer" in plugin["replaces"] and validate_plugin_identity(plugin) == []


def test_the_eval_gold_is_valid_with_at_least_ten_cases_and_a_no_match():
    from muro.evals import validate_cases
    cases = json.loads((MUIUX / "eval-cases.json").read_text(encoding="utf-8"))
    assert validate_cases(cases, list(CAPS.values())) == [] and len(cases["cases"]) >= 10
    assert any(c["expect"]["status"] == "no_match" for c in cases["cases"])


def test_the_router_holds_every_capability_and_parses_under_the_text_cap():
    text = (MUIUX / "ROUTER.md").read_text(encoding="utf-8")
    rows = [line for line in text.splitlines() if line.startswith("| ") and not line.startswith("| id ")]
    assert len(rows) == len(CAPS) == len(parse_router(MUIUX / "ROUTER.md"))


def test_no_capability_body_hardcodes_the_dot_muro_state_folder():
    caps = parse_capabilities(MUIUX / "capabilities")
    rows = parse_router(MUIUX / "ROUTER.md")
    for cap in caps:
        assert ".muro/" not in cap.body, f"{cap.id} still hardcodes .muro/"
    assert validate_capabilities_and_router(caps, rows, plugin_slug="muiux") == []


def test_skill_md_synthesizes_domain_rich_bounded_discovery_description():
    manifest = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))
    caps = parse_capabilities(MUIUX / "capabilities")
    entries = json.loads((MUIUX / "entries.json").read_text(encoding="utf-8"))["entries"]
    skill_text = _skill(manifest["plugin"], "opencode", capabilities=caps, entries=entries)
    fm = skill_text.split("---")[1]
    desc_line = next(line for line in fm.splitlines() if line.startswith("description:"))
    desc = desc_line.split(":", 1)[1].strip()
    if desc.startswith('"'):
        desc = json.loads(desc)
    assert len(desc) <= 1024
    assert "Use when" in desc
    for keyword in ("landing", "Figma", "scroll", "DESIGN.md", "motion"):
        assert keyword.lower() in desc.lower(), keyword
    assert "coordinator" in skill_text
    assert "--classification" in skill_text


def test_the_focused_plan_of_the_whole_catalog_fits_inline_on_the_host(tmp_path):
    pkg = PACKAGE / "release" / "muiux" / "adapters" / "codex" / "skills" / "muiux"
    consumer = tmp_path / "consumer"
    consumer.mkdir()
    task = "Disegna in Figma la landing page di Lumo. Non abbiamo ancora una struttura dei contenuti."
    full = run(pkg, consumer, "plan", "--compact", "--task", task)
    out = run(pkg, consumer, "plan", "--compact", "--focus", "visual-direction,scroll-storytelling,design-guidance,canvas-design", "--task", task)
    assert len(out.encode("utf-8")) < INLINE_LIMIT < 30000, len(out.encode("utf-8"))
    brief_all = run(pkg, consumer, "plan", "--compact", "--brief", "--task", task)
    assert len(brief_all.encode("utf-8")) < len(out.encode("utf-8")) < len(full.encode("utf-8"))
    data = json.loads(out)
    assert "classification_path" not in data
    assert not Path(data["state_dir"]).resolve().is_relative_to(consumer.resolve())
    entries = {e["id"]: e for e in json.loads(full)["catalog"]}
    assert set(entries) == set(CAPS)
    authored = json.loads((MUIUX / "entries.json").read_text(encoding="utf-8"))["entries"]
    groups = [e for e in data["catalog"] if "id" not in e]
    assert len(groups) == len(authored) - 1
    assert all("muiux-" not in json.dumps(group["capabilities"]) for group in groups)
    assert entries["canvas-design"]["needs"][0]["capability"] == "visual-direction"
    assert entries["gsap-scrolltrigger"]["when"] == "stack:gsap"
    assert entries["css-scroll"]["conflicts"] == ["gsap-scrolltrigger"]
    assert not (consumer / ".muiux").exists()


def test_every_multi_intent_capability_of_the_example_declares_its_scope():
    from muro.core import parse_capability
    for path in sorted((PACKAGE / "capabilities").glob("*.md")):
        cap = parse_capability(path)
        if len(cap.intents) > 1:
            assert set(cap.intent_checks) == {intent["id"] for intent in cap.intents}, cap.id


def test_design_options_scopes_the_panel_checks_to_both_intents_and_the_variation_checks_to_one():
    cap = CAPS["design-options"]
    assert cap.checks_for("ui.design-variations") == [
        "options_differ_in_one_sentence", "both_ends_covered", "single_file_delivered", "recommendation_given",
        "tweaks_update_and_persist", "panel_hidden_when_off"]
    assert cap.checks_for("ui.tweak-controls") == ["single_file_delivered", "tweaks_update_and_persist",
                                                   "panel_hidden_when_off"]
    assert set(cap.check_conditions) == {"tweaks_update_and_persist", "panel_hidden_when_off"}


def test_the_landing_strategy_answers_two_checks_and_one_applies_only_to_a_landing_page():
    cap = CAPS["visual-direction"]
    checks = cap.checks_for("ui.landing-strategy")
    assert checks == ["single_primary_action", "proof_supported"] and "palette_applied" not in checks
    assert {name for name in checks if name in cap.check_conditions} == {"single_primary_action"}
    assert "landing page" in cap.check_conditions["single_primary_action"]


def test_the_guide_keeps_both_design_option_steps_of_its_documented_comparison():
    from muro.guide import _examples
    from muro.routing import catalog_digest, catalog_entries
    rows = parse_router(PACKAGE / "ROUTER.md")
    delivery = json.loads((PACKAGE / "delivery.json").read_text(encoding="utf-8"))
    digest = catalog_digest(catalog_entries(rows, CAPS), CAPS,
                            (ROOT / "prompts" / "classify.md").read_text(encoding="utf-8"), delivery)
    example = next(item for item in _examples(PACKAGE, rows, CAPS, digest) if item["title"].startswith("Temi a confronto"))
    assert example["path"] == ["design-options"]
    assert [(step["step"], step["intent"]) for step in example["steps"]] == [
        ("design-options#1", "ui.design-variations"), ("design-options#2", "ui.tweak-controls")]


def test_the_canvas_step_needs_the_website_step_only_for_a_landing_page():
    cap = CAPS["canvas-design"]
    assert [need["capability"] for need in cap.needs] == ["visual-direction"]
    assert "landing page" in cap.needs[0]["when"] and cap.after == []


def test_the_canvas_step_labels_its_condition_in_at_most_five_words():
    label = CAPS["canvas-design"].needs[0]["label"]
    assert label == "only landing without outline" and len(label.split()) <= 5


def test_muiux_gold_covers_abstention_and_operation_boundaries():
    cases = json.loads((MUIUX / "eval-cases.json").read_text(encoding="utf-8"))["cases"]
    by_id = {case["id"]: case for case in cases}
    assert any(case["expect"]["status"] == "needs_clarification" for case in cases)
    assert by_id["zsd-export-tokens"]["expect"]["selections"][0]["intent"] == "design-file.token-export"
    assert by_id["design-inspect-file-not-live-ui"]["expect"]["selections"][0]["intent"] == "design-file.document-review"
    assert by_id["settings-page-in-product"]["expect"]["status"] == "no_match"
    caps = {cap.id: cap for cap in parse_capabilities(MUIUX / "capabilities")}
    for case in cases:
        if any(len(caps[name].intents) > 1 or caps[name].needs for name in case["expect"]["capabilities"]):
            assert "selections" in case["expect"], case["id"]


def test_shipped_catalog_declares_no_forced_prerequisites(package, tmp_path):
    coordinator = Coordinator(package, tmp_path / "consumer")
    assert all(not cap.after for cap in coordinator.capabilities.values())
    task = "Design the landing page, then specify its scroll motion and build it"
    ids = ["visual-direction", "motion-principles", "gsap-scrolltrigger"]
    result = proposed(coordinator, task, ids, {"stack:gsap"})
    assert result["plan"] == ids


def test_active_bodies_deliver_outputs_without_direct_managed_map_writes(package, tmp_path):
    coordinator = Coordinator(package, tmp_path / "consumer")
    for name in ("visual-direction", "motion-principles", "gsap-scrolltrigger", "css-scroll", "canvas-design"):
        body = coordinator.capabilities[name].body
        assert "## Output handoff" in body, name
        assert "Do not edit" in body, name
        assert "Write outputs to `.muro/map.md" not in body, name
        assert "Write to `.muro/map.md" not in body, name


def test_the_website_step_names_its_source_files_under_the_packaged_scripts_folder(package, tmp_path):
    coordinator = Coordinator(package, tmp_path / "consumer")
    result = coordinator.confirm("Create a page", proposed(coordinator, "Create a page", ["visual-direction"])["plan"])
    assert '<package_root>/scripts/ai-design-skills/skills/landing-page-design' in result["instructions"]
    assert '<package_root>/skills/ai-design-skills' not in result["instructions"]


def test_the_canvas_step_requires_a_design_canvas_and_declares_no_hook():
    cap = CAPS["canvas-design"]
    assert any(tool["name"] == "design-canvas" and tool["required"] for tool in cap.tools)
    assert cap.hooks == []


def test_muiux_motion_discovery_covers_live_feedback_and_perceived_latency_complaints():
    manifest = json.loads((MUIUX / "sources.json").read_text(encoding="utf-8"))
    entries = json.loads((MUIUX / "entries.json").read_text(encoding="utf-8"))["entries"]
    caps = parse_capabilities(MUIUX / "capabilities")
    umbrella = frontmatter_description(_skill(manifest["plugin"], "codex", capabilities=caps, entries=entries))
    assert len(umbrella) <= 1024
    assert "interaction feedback" in umbrella.lower()
    motion = next(item for item in entries if item["name"] == "muiux-motion")
    description = frontmatter_description(
        _skill(manifest["plugin"], "codex", capabilities=caps, entry=motion, entries=entries)
    )
    assert len(description) <= 1024
    lowered = description.lower()
    for cue in ("immediate feedback", "listening", "perceived latency", "progressive"):
        assert cue in lowered, cue
    triggers = {case["id"]: case for case in json.loads((MUIUX / "trigger-eval-cases.json").read_text(encoding="utf-8"))["cases"]}
    assert triggers["mobile-dictation-missing-feedback-it"]["expect"] == {
        "action": "invoke",
        "skills": ["muiux-motion"],
    }
    routing = {case["id"]: case for case in json.loads((MUIUX / "eval-cases.json").read_text(encoding="utf-8"))["cases"]}
    assert routing["im-mobile-dictation-live-feedback"]["expect"]["selections"] == [
        {"capability": "interaction-motion", "intent": "ui.interaction-motion"}
    ]


def test_bespoke_craft_stays_inline_with_optional_material_effects(tmp_path):
    pkg = PACKAGE / "release" / "muiux" / "adapters" / "codex" / "skills" / "muiux"
    project = tmp_path / "consumer"
    project.mkdir()
    out = run(pkg, project, "plan", "--compact", "--focus", "muiux-bespoke-craft",
              "--task", "Prepara gli asset per la hero e applica una lente WebGPU.")
    assert len(out.encode("utf-8")) < INLINE_LIMIT
    catalog = {row["id"]: row for row in json.loads(out)["catalog"] if "id" in row}
    assert catalog["shader-effects"]["needs"][0]["capability"] == "tactile-visual-assets"
    assert {"tactile_direction", "tactile_assets"} <= set(catalog["shader-effects"]["reads"])
    assert "shader_effect" in catalog["bespoke-website"]["reads"]
    assert "shader_effect" not in catalog["bespoke-app-ui"]["reads"]
