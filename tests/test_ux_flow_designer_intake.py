"""Integration contract for thomaspraun/ux-flow-designer (ux-flows capability)."""
import json
import shutil

import pytest

from muro import check_sources, parse_capabilities, parse_router
from muro.delivery import validate_delivery
from muro.entries import validate_entries
from muro.runtime import Coordinator
from routing_helpers import ROOT, decision

from project_dir import PACKAGE  # the project file, unpacked
SOURCE = "ux-flow-designer"
COMMIT = "4d2052b3cb69884758a8f1f823ed9ecbb571c60a"


@pytest.fixture
def coordinator(tmp_path):
    package = tmp_path / "package"
    package.mkdir()
    shutil.copytree(PACKAGE / "capabilities", package / "capabilities")
    shutil.copytree(ROOT / "prompts", package / "prompts")
    for name in ("ROUTER.md", "sources.json", "delivery.json"):
        shutil.copy2(PACKAGE / name, package / name)
    return Coordinator(package, tmp_path / "consumer")


def test_manifest_pins_head_and_keeps_install_commands_intake_only():
    manifest = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))
    src = next(s for s in manifest["sources"] if s["id"] == SOURCE)
    assert src["repo_url"] == "https://github.com/thomaspraun/ux-flow-designer"
    assert (src["pin"], src["commit"]) == ("static", COMMIT) and "release" not in src
    assert src["license"] == "MIT" and "Thomas Praun" in src["copyright"]
    assert src["intake_only_paths"] == ["references/install-commands.md"]
    assert "README.md" in src["excluded_paths"]
    assert SOURCE in manifest["plugin"]["replaces"]


def test_ux_flows_capability_discovery_and_delivery():
    caps = {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}
    rows = {row.id: row for row in parse_router(PACKAGE / "ROUTER.md")}
    cap = caps["ux-flows"]
    assert cap.role == rows["ux-flows"].role == "ux-flow-architecture"
    assert cap.resumable is True and cap.hooks == [] and cap.conflicts == []
    assert [i["id"] for i in cap.intents] == ["ui.ux-flows"]
    assert cap.outputs == ["use_cases", "screen_map", "flow_diagrams", "ux_wireframes", "ux_handoff"]
    assert "<UF>/SKILL.source.md" in cap.body and "wireframe-template.html" in cap.body
    assert "mermaid-patterns.md" in cap.body and "UX-FLOWS.md" in cap.body
    assert "no dead ends" in cap.body.lower() and "zero javascript" in cap.body.lower()

    # Downstream consumers declare reads on ux_handoff and screen_map
    assert {"ux_handoff", "screen_map"} <= set(caps["ui-prototype"].reads)
    assert {"ux_handoff", "screen_map"} <= set(caps["ux-laws"].reads)

    entries = json.loads((PACKAGE / "entries.json").read_text(encoding="utf-8"))
    assert validate_entries(entries, list(caps.values()), json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))["plugin"]) == []
    ux_entry = next(e for e in entries["entries"] if e["name"] == "muiux-ux")
    assert "ux-flows" in ux_entry["capabilities"] and SOURCE in ux_entry["absorbs"]

    dl = json.loads((PACKAGE / "delivery.json").read_text(encoding="utf-8"))
    mine = [d for d in dl["decisions"] if d["source"] == SOURCE]
    assert {d["form"] for d in mine} == {"capability", "dropped"}
    assert validate_delivery({"decisions": mine}, [cap], {SOURCE}) == []
    assert "always_on" not in dl

    cases = {c["id"]: c["expect"] for c in json.loads((PACKAGE / "eval-cases.json").read_text(encoding="utf-8"))["cases"]}
    assert cases["uxfd-full-app-flows"]["capabilities"] == ["ux-flows"]


def test_ux_flows_is_resumable_as_a_single_step(coordinator):
    task = "Progetta i flussi utente, diagrammi Mermaid e wireframe cliccabili dell'app."
    ans = decision(coordinator, task, ["ux-flows"])
    plan = coordinator.propose(task, set(), classification=ans)
    assert plan["mode"] == "confirm" and plan["plan"] == ["ux-flows"]


def test_live_ux_flow_designer_passes_license_gate():
    manifest = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))
    src = next(s for s in manifest["sources"] if s["id"] == SOURCE)
    assert check_sources({"sources": [src]}, PACKAGE) == []
