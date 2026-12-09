"""designtaste (ethanplusai/designtaste): inspiration-led design from real reference sites and dt_... moodboards.

Pinned static at commit `6abea81c` (upstream publishes no Git tags or GitHub releases yet). The `design-taste`
skill, its four reference documents and `scripts/extract-style.mjs` become one resumable on-demand capability,
`reference-design`, under `muiux-reference-design`, absorbing both `designtaste` and `design-taste`. Root `BRAND.md` and
`/brand` authoring runs only when explicitly asked so `design-file` stays the sole writer of `DESIGN.md` and
`brand-identity` of `docs/brand-guidelines.md`; the zero-auth remote HTTP MCP (`https://designtaste.wtf/api/mcp/`)
is an optional tool rather than a session-wide plugin MCP server.
"""
import json
import shutil

import pytest

from muro import parse_capabilities, parse_router
from muro.runtime import Coordinator
from routing_helpers import ROOT

from project_dir import PACKAGE  # the project file, unpacked

SOURCE = "designtaste"
COMMIT = "6abea81c30e60b4f1f0af1488025570610a33ce5"
ENTRY = "muiux-reference-design"
CAPABILITY = "reference-design"
INTENTS = ["designtaste.moodboard", "designtaste.reference-page", "designtaste.reference-piece"]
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


def test_manifest_pins_the_static_commit_and_keeps_backend_and_manifests_intake_only():
    manifest = read_json("sources.json")
    src = next(source for source in manifest["sources"] if source["id"] == SOURCE)
    assert src["repo_url"] == "https://github.com/ethanplusai/designtaste"
    assert (src["pin"], src.get("release"), src["commit"]) == ("static", None, COMMIT)
    assert src["license"] == "MIT" and "Ethan Rogers" in src["copyright"]
    assert {
        "skills/design-taste/SKILL.md",
        "skills/design-taste/references/*.md",
        "skills/design-taste/scripts/extract-style.mjs",
        ".claude-plugin/marketplace.json",
        "package.json",
        "README.md",
        "api/**",
    } == set(src["selected_paths"])
    assert {".claude-plugin/marketplace.json", "package.json", "README.md", "api/**"} == set(src["intake_only_paths"])
    assert {"designtaste", "design-taste"} <= set(manifest["plugin"]["replaces"])


def test_release_packages_the_skill_references_and_extractor_only():
    shipped = RELEASE / "scripts" / SOURCE / "skills" / "design-taste"
    assert (shipped / "SKILL.source.md").is_file()
    assert (shipped / "scripts" / "extract-style.mjs").is_file()
    assert sorted(path.name for path in (shipped / "references").glob("*.md")) == [
        "brand-standard.md",
        "designtaste-mcp.md",
        "recreating-a-design.md",
        "studying-live-sites.md",
    ]
    for unpackaged in ("api", "apps", ".claude-plugin", "package.json", "README.md"):
        assert not (RELEASE / "scripts" / SOURCE / unpackaged).exists(), unpackaged


def test_reference_design_capability_matches_router_intents_and_check_scope():
    caps = catalog()
    cap = caps[CAPABILITY]
    row = next(r for r in parse_router(PACKAGE / "ROUTER.md") if r.id == CAPABILITY)
    assert cap.role == row.role == "inspiration-led-design"
    assert cap.resumable is True
    assert cap.outputs == ["reference_brief", "reference_design"] == row.outputs_list()
    assert [intent["id"] for intent in cap.intents] == INTENTS == row.intents_list()
    assert set(cap.intent_checks) == set(INTENTS)
    assert cap.intent_checks["designtaste.moodboard"] == ["references_grounded_visually"]
    assert "piece_states_and_host_fit" in cap.intent_checks["designtaste.reference-piece"]
    assert "piece_states_and_host_fit" not in cap.intent_checks["designtaste.reference-page"]
    assert set(cap.check_conditions) == {"gap_comparison_resolved"}
    assert cap.conflicts == ["aesthetic-direction"]
    assert {"design_file", "offer", "page_outline"} == set(cap.reads)
    mcp_tool = next(tool for tool in cap.tools if tool["name"] == "designtaste-mcp")
    assert mcp_tool["required"] is False and "https://designtaste.wtf/api/mcp/" in mcp_tool["purpose"]
    body, _, sources = cap.body.partition("\n## Sources")
    assert "extract-style.mjs" in body and "--section" in body and "--compare" in body
    assert "Changes for coexistence (ADR-0017)" in sources and "- Relations:" in sources


def test_delivery_drops_session_wide_remote_mcp_and_typed_command():
    delivery = read_json("delivery.json")
    decisions = [d for d in delivery["decisions"] if d["source"] == SOURCE]
    assert {target for d in decisions if d["form"] == "capability" for target in d["targets"]} == {CAPABILITY}
    assert all(d["form"] in {"capability", "dropped"} for d in decisions)
    assert any(d["form"] == "dropped" and "https://designtaste.wtf/api/mcp/" in d["content"] for d in decisions)
    assert "server_review" not in delivery
    entries = {entry["name"]: entry for entry in read_json("entries.json")["entries"]}
    assert CAPABILITY in entries[ENTRY]["capabilities"]
    assert {"designtaste", "design-taste"} <= set(entries[ENTRY]["absorbs"])


def test_reference_design_coexists_with_landing_strategy_and_single_owner_design_files(coordinator):
    caps = catalog()
    assert "reference_design" in caps["design-file"].reads
    assert "reference_design" in caps["brand-identity"].reads

    # Strategy from visual-direction can precede a reference-anchored page build.
    strategy_chain = propose(
        coordinator,
        "Define our landing offer and outline first, then build the page from DesignTaste inspiration.",
        [
            {"capability": "visual-direction", "intent": "ui.landing-strategy"},
            {"capability": CAPABILITY, "intent": "designtaste.reference-page"},
        ],
    )
    assert (strategy_chain["mode"], strategy_chain["plan"]) == ("confirm", ["visual-direction", CAPABILITY])

    # A reference-anchored page build can hand reference_design to design-file for DESIGN.md.
    design_md_chain = propose(
        coordinator,
        "Redesign our homepage in the style of linear.app and save the resulting rules in DESIGN.md.",
        [
            {"capability": CAPABILITY, "intent": "designtaste.reference-page"},
            {"capability": "design-file", "intent": "design-file.create"},
        ],
    )
    assert (design_md_chain["mode"], design_md_chain["plan"]) == ("confirm", [CAPABILITY, "design-file"])

    # aesthetic-direction and reference-design conflict as mutually exclusive look authorities.
    with pytest.raises(ValueError, match="(?i)conflict"):
        propose(
            coordinator,
            "Choose an unbranded app look and clone linear.app at the same time.",
            [
                {"capability": "aesthetic-direction", "intent": "ui.aesthetic-direction"},
                {"capability": CAPABILITY, "intent": "designtaste.reference-page"},
            ],
        )


def test_moodboard_and_piece_steps_request_only_their_scoped_checks(coordinator):
    moodboard_task = "Find 5 inspiration websites on DesignTaste and make a dt_... moodboard before building."
    moodboard_proposal = propose(
        coordinator, moodboard_task, [{"capability": CAPABILITY, "intent": "designtaste.moodboard"}]
    )
    assert (moodboard_proposal["mode"], moodboard_proposal["plan"]) == ("confirm", [CAPABILITY])
    step = coordinator.confirm(moodboard_task, moodboard_proposal["plan"])
    assert step["checks"] == ["references_grounded_visually"]

    piece_task = "Extract only the pricing section from https://stripe.com and fit it into our pricing page."
    piece_proposal = propose(
        coordinator,
        piece_task,
        [
            {"capability": CAPABILITY, "intent": "designtaste.reference-piece"},
            {"capability": "design-review", "intent": "ui.accessibility-audit"},
        ],
    )
    piece_step = coordinator.confirm(piece_task, piece_proposal["plan"])
    assert "piece_states_and_host_fit" in piece_step["checks"]
    assert "references_grounded_visually" not in piece_step["checks"]
    assert "gap_comparison_resolved" in piece_step["check_conditions"]
