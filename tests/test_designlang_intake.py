"""designlang (Manavarya09/design-extract): the design language of a live website, measured by a pinned CLI.

Pinned to tag v13.4.1 (`189d5ea0`), the version npm publishes as latest; the repository's GitHub Releases page
stops at v13.3.2. The extract-design skill and its fourteen commands become five on-demand capabilities in the
entry `muiux-design-language`, each running `npx designlang@13.4.1`; the CLI's code and its MCP server stay
intake-only. Two typed commands are kept. The measured values get output keys of their own: a measured site is
often someone else's, so it never becomes the project's `design_tokens`, and `design-file` stays the only writer of
DESIGN.md. Runtime selections are fixture decisions supplied by the tests, never a classifier.
"""
import json
import shutil

import pytest

from muro import parse_capabilities
from muro.runtime import Coordinator
from routing_helpers import ROOT

from project_dir import PACKAGE  # the project file, unpacked

SOURCE = "designlang"
COMMIT = "189d5ea0aed63977f4e6d9495b9d9cf4524fae49"
ENTRY = "muiux-design-language"
CAPS = {
    "site-design-extraction": ("site_design_language", ["designlang.extract", "designlang.site-system"]),
    "site-design-handoff": ("site_design_handoff", ["designlang.pack", "designlang.brand-book", "designlang.studio"]),
    "site-design-assessment": ("site_design_assessment",
                               ["designlang.grade", "designlang.battle", "designlang.dna", "designlang.diff"]),
    "site-design-derivation": ("derived_site_design", ["designlang.remix", "designlang.theme-swap", "designlang.pair"]),
    "design-fidelity": ("fidelity_report",
                        ["designlang.verify", "designlang.clone-fidelity", "designlang.fidelity-gallery"]),
}
EXTRACT = {"capability": "site-design-extraction", "intent": "designlang.extract"}
STUDIO = {"capability": "site-design-handoff", "intent": "designlang.studio"}
RELEASE = PACKAGE / "release" / "muiux"


def read_json(name):
    return json.loads((PACKAGE / name).read_text(encoding="utf-8"))


def catalog():
    return {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}


def studio_needs(applies):
    return [{"requires": "site-design-extraction", "applies": applies, "reason": "Fixture judgment."}]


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
    decision = {**request["context"], "status": "selected", "reason": "Fixture decision.", "questions": [],
                "selections": [{"reason": "Fixture selection.", **selection} for selection in selections]}
    return coordinator.propose(task, set(), classification=decision)


def submit(coordinator, step):
    payload = {"outputs": {name: json.dumps({"kind": "fixture"}) for name in step["required_outputs"]},
               "checks": [{"name": name, "status": "pass", "evidence": "Fixture."} for name in step["checks"]]}
    return coordinator.step_atomic(payload, step["map_id"], step["step_id"])


def test_the_manifest_pins_the_npm_release_and_keeps_the_cli_code_intake_only():
    manifest = read_json("sources.json")
    src = next(source for source in manifest["sources"] if source["id"] == SOURCE)
    assert src["repo_url"] == "https://github.com/Manavarya09/design-extract"
    assert (src["pin"], src["release"], src["commit"]) == ("release", "v13.4.1", COMMIT)
    assert src["license"] == "MIT" and "Manavarya Singh" in src["copyright"]
    assert {"server.json", "package.json", "bin/design-extract.js", "src/**"} <= set(src["intake_only_paths"])
    assert next(dep for dep in src["runtime_deps"] if dep["name"] == SOURCE)["version"] == "13.4.1"
    assert SOURCE in manifest["plugin"]["replaces"]


def test_the_release_ships_the_skill_and_commands_and_the_typed_commands_are_user_only():
    shipped = RELEASE / "scripts" / SOURCE
    assert sorted(path.name for path in shipped.iterdir()) == ["commands", "skills"]
    assert (shipped / "skills" / "extract-design" / "SKILL.source.md").is_file()
    assert len(list((shipped / "commands").glob("*.md"))) == 14
    for command in ("muiux-extract", "muiux-fidelity"):
        skill = (RELEASE / "adapters" / "claude-code" / "skills" / command / "SKILL.md").read_text(encoding="utf-8")
        assert "\ndisable-model-invocation: true\n" in skill, command


@pytest.mark.parametrize("name", sorted(CAPS))
def test_each_capability_answers_its_intents_with_the_pinned_cli(name):
    cap = catalog()[name]
    output, intents = CAPS[name]
    assert cap.outputs == [output] and [intent["id"] for intent in cap.intents] == intents
    assert set(cap.intent_checks) == set(intents)
    assert any(tool["name"] == "designlang-cli" and tool["required"] for tool in cap.tools)
    body, _, sources = cap.body.partition("\n## Sources")
    assert "npx designlang@13.4.1" in body
    assert "designlang" in sources and "- Relations:" in sources


def test_a_measured_site_reaches_design_file_and_brand_identity_but_never_the_project_tokens():
    caps = catalog()
    measured = {output for output, _ in CAPS.values()}
    assert "design_tokens" not in measured
    readers = {cap.id for cap in caps.values() if measured & set(cap.reads)} - set(CAPS)
    assert readers == {"design-file", "brand-identity"}
    assert "site_design_language" in caps["design-file"].reads
    assert "site_design_handoff" in caps["brand-identity"].reads
    for intent in CAPS["site-design-extraction"][1]:
        assert "outputs_kept_out_of_project_files" in caps["site-design-extraction"].checks_for(intent)


def test_delivery_keeps_two_typed_commands_and_drops_the_mcp_server():
    delivery = read_json("delivery.json")
    decisions = [d for d in delivery["decisions"] if d["source"] == SOURCE]
    assert {target for d in decisions if d["form"] == "capability" for target in d["targets"]} == set(CAPS)
    assert {d["command"] for d in decisions if d["form"] == "command"} == {"muiux-extract", "muiux-fidelity"}
    commands = {command["name"]: command["capabilities"] for command in delivery["commands"]}
    assert commands["muiux-extract"] == ["site-design-extraction"]
    assert commands["muiux-fidelity"] == ["design-fidelity"]
    assert any(d["form"] == "dropped" and "server.json" in d["content"] for d in decisions)
    assert all(d["form"] != "mcp-server" for d in decisions) and "server_review" not in delivery


def test_the_smart_keys_are_optional_and_openai_is_shared_with_snapai():
    credentials = {credential["env"]: credential for credential in read_json("delivery.json")["credentials"]}
    for env in ("ANTHROPIC_API_KEY", "ATLASCLOUD_API_KEY", "ATLAS_CLOUD_API_KEY"):
        assert credentials[env]["required"] is False, env
        assert credentials[env]["used_by"]["capabilities"] == ["site-design-extraction"], env
    assert {"snapai", SOURCE} <= set(credentials["OPENAI_API_KEY"]["used_by"]["sources"])


def test_the_entry_absorbs_designlang_and_the_extract_design_name_stays_with_design_file():
    entries = {entry["name"]: entry for entry in read_json("entries.json")["entries"]}
    assert entries[ENTRY]["capabilities"] == list(CAPS) and entries[ENTRY]["absorbs"] == [SOURCE]
    assert "extract-design" in entries["muiux-design-file"]["absorbs"]


def test_the_studio_needs_an_extraction_only_when_none_exists(coordinator):
    task = "Non ho ancora estratto niente: prendi il design di https://linear.app e aprimi lo studio."
    with pytest.raises(ValueError, match="needs site-design-extraction"):
        propose(coordinator, task, [{**STUDIO, "needs": studio_needs(True)}])
    chained = propose(coordinator, task, [EXTRACT, {**STUDIO, "needs": studio_needs(True)}])
    assert (chained["mode"], chained["plan"]) == ("confirm", ["site-design-extraction", "site-design-handoff"])
    task = "C'è già l'estrazione di ieri: aprimi lo studio di designlang."
    direct = propose(coordinator, task, [{**STUDIO, "needs": studio_needs(False)}])
    assert (direct["mode"], direct["capability"]) == ("direct", "site-design-handoff")
    assert direct["checks"] == ["run_succeeded_or_reported", "studio_url_handed_over"]


def test_a_clone_score_then_its_gallery_are_two_steps_of_one_role(coordinator):
    task = "Misura la fedeltà del mio clone e poi costruisci la galleria dei punteggi."
    proposal = propose(coordinator, task, [
        {"capability": "design-fidelity", "intent": "designlang.clone-fidelity", "step_id": "design-fidelity#1"},
        {"capability": "design-fidelity", "intent": "designlang.fidelity-gallery", "step_id": "design-fidelity#2"}])
    assert proposal["plan"] == ["design-fidelity#1", "design-fidelity#2"]
    score = coordinator.confirm(task, proposal["plan"])
    assert score["checks"] == ["run_succeeded_or_reported", "fidelity_score_and_plan_reported",
                               "threshold_outcome_stated"]
    assert "--min" in score["check_conditions"]["threshold_outcome_stated"]
    gallery = submit(coordinator, score)
    assert gallery["step_id"] == "design-fidelity#2"
    assert gallery["checks"] == ["run_succeeded_or_reported", "gallery_built_from_reports"]
    assert "design-fidelity#1.fidelity_report" in gallery["recorded_outputs"]
