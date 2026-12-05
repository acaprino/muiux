"""better-ui: Jakub Krehel's surface & icon craft skill as one on-demand capability, surface-polish.

The upstream has no release or tag: the pin follows its head, matching better-layout at the same commit.
These tests read local package metadata only; the separately recorded source check/build verifies the
actual pinned remote. Runtime selections are explicit host-AI response fixtures, never a classifier.
"""
import json
import shutil

import pytest

from muro import parse_capabilities, parse_router
from muro.delivery import validate_delivery
from muro.entries import validate_entries
from muro.runtime import Coordinator
from routing_helpers import ROOT, decision

from project_dir import PACKAGE  # the project file, unpacked

SOURCE = "better-ui"
COMMIT = "672ae44ace6aaed65b86cbb1e2fd6fbea0e79578"
CAPABILITY = "surface-polish"
INTENTS = ["ui.surface-polish", "ui.surface-review"]
FILES = [
    "skills/better-ui/SKILL.md",
    "skills/better-ui/surfaces.md",
    "skills/better-ui/icons.md",
    "skills/better-ui/reporting.md",
]


def read_json(name):
    return json.loads((PACKAGE / name).read_text(encoding="utf-8"))


def catalog():
    return {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}


def before_sources(cap):
    return cap.body.split("## Sources", 1)[0]


@pytest.fixture
def coordinator(tmp_path):
    package = tmp_path / "package"
    package.mkdir()
    shutil.copytree(PACKAGE / "capabilities", package / "capabilities")
    shutil.copytree(ROOT / "prompts", package / "prompts")
    for name in ("ROUTER.md", "sources.json", "delivery.json"):
        shutil.copy2(PACKAGE / name, package / name)
    return Coordinator(package, tmp_path / "consumer")


def test_manifest_pins_the_original_upstream_head_matching_better_layout():
    manifest = read_json("sources.json")
    src = next(source for source in manifest["sources"] if source["id"] == SOURCE)
    layout = next(source for source in manifest["sources"] if source["id"] == "better-layout")
    assert src["repo_url"] == "https://github.com/jakubkrehel/skills" == layout["repo_url"]
    assert (src["pin"], src["commit"]) == ("static", COMMIT) == (layout["pin"], layout["commit"])
    assert "release" not in src
    assert src["license"] == "MIT" and "Jakub Krehel" in src["copyright"]
    assert set(FILES + ["LICENSE"]) == set(src["selected_paths"])
    assert "intake_only_paths" not in src and "notice_paths" not in src
    assert "skills/better-ui/agents/**" in src["excluded_paths"]
    assert src["runtime_deps"] == [] and src["intake"]["goal"].strip()
    assert SOURCE in manifest["plugin"]["replaces"]


def test_the_procedure_matches_the_router_and_keeps_source_provenance():
    cap = catalog()[CAPABILITY]
    row = next(row for row in parse_router(PACKAGE / "ROUTER.md") if row.id == CAPABILITY)
    assert cap.role == row.role == "surface-polish"
    assert [intent["id"] for intent in cap.intents] == INTENTS == row.intents_list()
    assert cap.outputs == ["surface_changes", "surface_report"] == row.outputs_list()
    assert cap.after == row.after_list() == [] and cap.when == "—"
    assert cap.needs == [] and cap.hooks == [] and cap.conflicts == []
    assert set(cap.reads) == {
        "design_file", "design_tokens", "palette", "typography",
        "aesthetic_direction", "constraints", "motion-spec",
    }
    assert set(cap.intent_checks) == set(INTENTS)
    assert "report_in_source_format" in cap.intent_checks["ui.surface-review"]
    assert "report_in_source_format" not in cap.intent_checks["ui.surface-polish"]
    assert set(cap.check_conditions) == {"project_conventions_respected"}
    sources = cap.body.split("## Sources", 1)[1]
    assert SOURCE in sources and COMMIT in sources and "pin `static`" in sources and "MIT" in sources
    assert all(intent in cap.body for intent in INTENTS) and "Changes for coexistence (ADR-0017)" in sources
    body = before_sources(cap)
    assert "<package_root>/scripts/better-ui/SKILL.source.md" in body and "skills/better-ui/SKILL.md" not in body
    for name in ("surfaces.md", "icons.md", "reporting.md"):
        assert name in body, name
    for check in cap.checks:
        assert f"**{check}**" in cap.body
    # Absent sibling skills are never named in the operative body.
    for sibling in ("better-accessibility", "better-typography", "better-interface",
                    "better-motion", "better-colors", "better-writing"):
        assert sibling not in body, sibling


def test_source_numbers_and_conditions_are_carried_unchanged():
    body = catalog()[CAPABILITY].body
    for phrase in (
        "outerRadius = innerRadius + padding + borderWidth",
        "Past `24px` of padding",
        "`2px` less padding on its icon side",
        "translateX(2px)",
        "oklch(0 0 0 / 0.06)",
        "oklch(1 0 0 / 0.08)",
        "border: 1px solid transparent",
        "forced-colors",
        "oklch(0 0 0 / 0.1)",
        "oklch(1 0 0 / 0.1)",
        "@media (hover: hover)",
        "-webkit-tap-highlight-color: transparent",
        "overscroll-behavior: contain",
        "`1.5px`",
        "`2px`",
        "`2.5px`",
        "absoluteStrokeWidth",
        "vector-effect: non-scaling-stroke",
        "`currentColor`",
        "scale: -1 1",
        "`Not verified`",
        "No actionable UI-polish findings",
    ):
        assert phrase in body, phrase
    tools = {tool["name"]: tool for tool in catalog()[CAPABILITY].tools}
    assert tools["file-access"]["required"] is True and tools["browser"]["required"] is False


def test_delivery_registers_nothing_and_accounts_for_every_part():
    document = read_json("delivery.json")
    mine = [item for item in document["decisions"] if item["source"] == SOURCE]
    assert {item["form"] for item in mine} == {"capability", "dropped"}
    assert {target for item in mine for target in item["targets"]} == {CAPABILITY}
    assert validate_delivery({"decisions": mine}, [catalog()[CAPABILITY]], {SOURCE}) == []
    content = "\n".join(item["content"] for item in mine)
    for part in FILES[:1] + ["surfaces.md", "icons.md", "reporting.md",
                             "better-interface", "frontmatter description"]:
        assert part in content, part
    assert not any(wiring["capability"] == CAPABILITY for wiring in document.get("hooks", []))


def test_the_method_is_discoverable_and_harmonized_with_siblings():
    caps = catalog()
    entries = read_json("entries.json")
    assert validate_entries(entries, list(caps.values()), read_json("sources.json")["plugin"]) == []
    entry = next(item for item in entries["entries"] if item["name"] == "muiux-polish")
    assert CAPABILITY in entry["capabilities"] and SOURCE in entry["absorbs"]
    assert "concentric border radius" in entry["description"] and len(entry["description"]) <= 1024
    examples = read_json("guide-examples.json")["examples"]
    shown = {(s["capability"], s["intent"]) for example in examples for s in example["selections"]}
    assert {(CAPABILITY, intent) for intent in INTENTS} <= shown
    expected = {case["id"]: case["expect"] for case in read_json("eval-cases.json")["cases"]}
    assert expected["bu-polish-surfaces-and-icons"]["selections"] == [{"capability": CAPABILITY, "intent": INTENTS[0]}]
    assert expected["bu-surface-review-report-only"]["selections"] == [{"capability": CAPABILITY, "intent": INTENTS[1]}]
    assert expected["bu-icon-swap-animation-stays-interaction-motion"]["capabilities"] == ["interaction-motion"]
    # Neighbours state the boundary from their side too.
    assert "surface polish" in json.dumps(caps["layout-structure"].intents)
    assert "surface polish" in json.dumps(caps["interface-polish"].intents)
    assert "`surface-polish`" in caps["layout-structure"].body


@pytest.mark.parametrize("task", [
    "Fix nested border-radius, forced-colors shadow borders and SVG icon strokes in Card.tsx.",
    "Review Toolbar.tsx for stuck touch hover, tinted image outlines and RTL icon mirroring; change nothing.",
])
def test_explicit_ai_fixtures_select_surface_polish_as_one_direct_step(coordinator, task):
    answer = decision(coordinator, task, [CAPABILITY])
    result = coordinator.propose(task, set(), classification=answer)
    assert result["mode"] == "direct" and result["capability"] == CAPABILITY
    assert result["required_outputs"] == ["surface_changes", "surface_report"]
    assert not coordinator.state_dir.exists()


@pytest.mark.parametrize("task, capability", [
    ("Fix checkout.tsx so it does not overflow at 320px or break RTL layout.", "layout-structure"),
    ("Add a smooth 2px blur cross-fade when the bookmark icon toggles.", "interaction-motion"),
])
def test_explicit_negation_fixtures_preserve_existing_owners(coordinator, task, capability):
    answer = decision(coordinator, task, [capability])
    result = coordinator.propose(task, set(), classification=answer)
    assert result.get("capability") == capability or result["plan"] == [capability]
