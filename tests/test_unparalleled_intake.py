"""unparalleled (Phantom-Con-Artist/unparalleled-skillset): deterministic engines and bespoke UI/web craft.

Pinned static at commit `48caf5d8` (MIT). Extracted into four on-demand capabilities under `muiux-bespoke-craft`:
`design-reasoning`, `bespoke-app-ui`, `bespoke-website` and `deterministic-design-audit`, plus typed commands
`muiux-intent` and `muiux-audit`. Working artifacts default to `.unparalleled/` so `design-file` remains sole writer of
`DESIGN.md` and `brand-identity` of `docs/brand-guidelines.md`; `packages/color-intelligence` (altered Apache-2.0
Section 8) and `packages/studio-*` (OFL fonts and write-capable MCP server) stay omitted.
"""
import json
import shutil

import pytest

from muro import parse_capabilities, parse_router
from muro.runtime import Coordinator
from routing_helpers import ROOT

from project_dir import PACKAGE

SOURCE = "unparalleled"
COMMIT = "48caf5d8e6766fb1799e4c2dca9cd0c50a671840"
ENTRY = "muiux-bespoke-craft"
CAPABILITIES = ("design-reasoning", "bespoke-app-ui", "bespoke-website", "deterministic-design-audit")
REPLACES = {"unparalleled", "unparalleled-skillset", "unparalleled-ui", "unparalleled-website"}
RELEASE = PACKAGE / "release" / "muiux"


def read_json(name):
    return json.loads((PACKAGE / name).read_text(encoding="utf-8"))


def catalog():
    return {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}


@pytest.fixture
def coordinator(tmp_path):
    package = tmp_path / "package"
    package.mkdir()
    shutil.copytree(PACKAGE / "capabilities", package / "capabilities")
    shutil.copytree(ROOT / "prompts", package / "prompts")
    for name in ("ROUTER.md", "sources.json", "delivery.json"):
        shutil.copy2(PACKAGE / name, package / name)
    return Coordinator(package, tmp_path / "consumer")


def propose(coordinator, task, selections):
    request = coordinator.propose(task, set())
    assert request["mode"] == "classification-required"
    decision = {
        **request["context"],
        "status": "selected",
        "reason": "Fixture decision.",
        "questions": [],
        "selections": [{"reason": "Fixture selection.", **selection} for selection in selections],
    }
    return coordinator.propose(task, set(), classification=decision)


def test_manifest_pins_static_mit_commit_and_declares_wasm_weights_and_wada_notices():
    manifest = read_json("sources.json")
    src = next(source for source in manifest["sources"] if source["id"] == SOURCE)
    assert src["repo_url"] == "https://github.com/Phantom-Con-Artist/unparalleled-skillset"
    assert (src["pin"], src.get("release"), src["commit"]) == ("static", None, COMMIT)
    assert src["license"] == "MIT" and "Subhradeep Sarkar" in src["copyright"]
    assert src["notice_paths"] == [".agents/skills/unparalleled/engine/palettes/SOURCES.md"]
    assert set(src["media_paths"]) == {
        ".agents/skills/unparalleled/engine/audit/unparalleled_audit.wasm",
        ".agents/skills/unparalleled/engine/intent/model/embeddings.i8",
        ".agents/skills/unparalleled/engine/intent/model/embeddings.scale.f32",
        ".agents/skills/unparalleled/engine/intent/model/heads.bin",
    }
    assert REPLACES <= set(manifest["plugin"]["replaces"])
    omitted = {p for item in src["omissions"] for p in item["paths"]}
    assert "packages/color-intelligence/**" in omitted


def test_release_ships_skills_wasm_intent_weights_and_wada_notices_without_unpackaged_files():
    skills = RELEASE / "scripts" / SOURCE / ".agents" / "skills"
    for name in ("unparalleled", "unparalleled-ui", "unparalleled-website"):
        assert (skills / name / "SKILL.source.md").is_file(), name
        assert not (skills / name / "SKILL.md").exists(), name
        assert not (skills / name / "scripts" / "validate-skill.mjs").exists(), name
    assert (skills / "unparalleled" / "engine" / "audit" / "unparalleled_audit.wasm").is_file()
    assert (skills / "unparalleled" / "engine" / "intent" / "model" / "embeddings.i8").is_file()
    assert (skills / "unparalleled" / "engine" / "palettes" / "SOURCES.md").is_file()
    notice = (RELEASE / "NOTICE.md").read_text(encoding="utf-8")
    assert "scripts/unparalleled/.agents/skills/unparalleled/engine/palettes/SOURCES.md" in notice
    for unpackaged in ("package.json", "README.md", "lib", "packages"):
        assert not (RELEASE / "scripts" / SOURCE / unpackaged).exists(), unpackaged


def test_capabilities_entry_and_typed_commands_are_coherent_and_carry_no_hooks_or_servers():
    caps = catalog()
    rows = {r.id: r for r in parse_router(PACKAGE / "ROUTER.md")}
    for cid in CAPABILITIES:
        assert cid in caps and cid in rows
        assert caps[cid].outputs == rows[cid].outputs_list()
        assert [i["id"] for i in caps[cid].intents] == rows[cid].intents_list()
        assert caps[cid].hooks == []
    delivery = read_json("delivery.json")
    decisions = [d for d in delivery["decisions"] if d["source"] == SOURCE]
    assert {t for d in decisions if d["form"] == "capability" for t in d["targets"]} == set(CAPABILITIES)
    assert {d["command"] for d in decisions if d["form"] == "command"} == {"muiux-intent", "muiux-audit"}
    assert "hooks" not in delivery and "mcp_servers" not in delivery and "server_review" not in delivery
    entries = {e["name"]: e for e in read_json("entries.json")["entries"]}
    assert entries[ENTRY]["capabilities"] == list(CAPABILITIES)
    assert set(entries[ENTRY]["absorbs"]) == REPLACES


def test_coexistence_links_and_conflicts_hold_at_runtime(coordinator):
    caps = catalog()
    assert {"intent_read", "design_reasoning_kit"} <= set(caps["design-file"].reads)
    assert "design_reasoning_kit" in caps["brand-identity"].reads

    wada_to_design_md = propose(
        coordinator,
        "Adapt a Sanzo Wada palette around #1D5B4C and persist it in DESIGN.md.",
        [
            {"capability": "design-reasoning", "intent": "unparalleled.wada-palette"},
            {"capability": "design-file", "intent": "design-file.update"},
        ],
    )
    assert (wada_to_design_md["mode"], wada_to_design_md["plan"]) == ("confirm", ["design-reasoning", "design-file"])

    with pytest.raises(ValueError, match="(?i)conflict"):
        propose(
            coordinator,
            "Build a marketing landing page and a data-dense admin table in the same step.",
            [
                {"capability": "visual-direction", "intent": "ui.visual-direction"},
                {"capability": "bespoke-app-ui", "intent": "unparalleled.app-ui"},
            ],
        )
