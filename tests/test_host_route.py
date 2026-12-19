"""Each host adapter's coordinator runs whole routes, driven as a host drives it.

No model takes part. For every routing case that expects several capabilities, the test starts the coordinator
server that the adapter's own MCP file declares, with the variable the host sets for the plugin's folder, and
walks the route through the `coordinate` tool: the catalog for the request, the decision (a fixture built from
the case's expected answer), the confirmation, then each step with its outputs and checks until the map is
completed. It holds what a host depends on at run time: the server starts from the adapter's folder, the plan is
the route the case expects, each step hands over its method, a later step is given what the earlier ones
recorded, and the map completes only once every check has a result.
"""
import json
import os
import subprocess
import sys

import pytest

from store_project import CAPABILITIES, RELEASE, ROUTING_CASES, SLUG
from muro.evals import _expected_route

# host: the MCP file of its adapter, and the variable the host sets to the adapter's folder.
HOSTS = {"claude-code": (".mcp.json", "CLAUDE_PLUGIN_ROOT"), "codex": ("mcp.json", "PLUGIN_ROOT"),
         "antigravity": ("mcp_config.json", "PLUGIN_ROOT")}
CHAINS = [case for case in ROUTING_CASES if case["expect"]["status"] == "selected"
          and len(case["expect"]["capabilities"]) > 1
          and len(set(case["expect"]["capabilities"])) == len(case["expect"]["capabilities"])]
LONGEST = max(CHAINS, key=lambda case: len(case["expect"]["capabilities"]), default=None)


class Host:
    """One coordinator server, started as the host starts it, in a project of its own."""

    def __init__(self, host, tmp_path):
        mcp_file, variable = HOSTS[host]
        adapter = RELEASE / "adapters" / host
        servers = json.loads((adapter / mcp_file).read_text(encoding="utf-8"))["mcpServers"]
        assert f"{SLUG}-coordinator" not in servers
        server = servers[SLUG]
        assert server["args"][-1] == "coordinator-server"
        argv = [server["command"], *server.get("args", [])]
        argv = [sys.executable if argv[0] == "python" else argv[0],
                *[part.replace("${" + variable + "}", str(adapter)) for part in argv[1:]]]
        assert not [part for part in argv if "${" in part], f"{host}: a variable the host does not set: {argv}"
        self.project = tmp_path / "project"
        self.project.mkdir(parents=True)
        env = {**os.environ, variable: str(adapter), "MURO_STATE_HOME": str(tmp_path / "state"),
               "PYTHONDONTWRITEBYTECODE": "1"}
        self.process = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                        text=True, encoding="utf-8", env=env, cwd=self.project)
        self.sent = 0
        hello = self.rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                        "clientInfo": {"name": "store-tests", "version": "0"}})
        assert hello["serverInfo"]["name"] == SLUG
        plugin = json.loads((RELEASE / "sources.json").read_text(encoding="utf-8"))["plugin"]
        assert hello["serverInfo"]["title"] == plugin["name"]
        self.rpc("notifications/initialized", answer=False)

    def rpc(self, method, params=None, answer=True):
        self.sent += 1
        message = {"jsonrpc": "2.0", "method": method}
        if params is not None:
            message["params"] = params
        if answer:
            message["id"] = self.sent
        self.process.stdin.write(json.dumps(message) + "\n")
        self.process.stdin.flush()
        while answer:
            line = self.process.stdout.readline()
            assert line, f"the coordinator server stopped while answering {method}"
            reply = json.loads(line)
            if reply.get("id") == self.sent:
                return reply["result"]

    def coordinate(self, **arguments):
        result = self.rpc("tools/call", {"name": "coordinate", "arguments": {"project": str(self.project), **arguments}})
        text = "".join(part.get("text", "") for part in result["content"])
        assert not result.get("isError"), text
        return json.loads(text)

    def refused(self, **arguments):
        result = self.rpc("tools/call", {"name": "coordinate", "arguments": {"project": str(self.project), **arguments}})
        assert result.get("isError"), "the coordinator accepted what it had to refuse"
        return "".join(part.get("text", "") for part in result["content"])

    def close(self):
        self.process.kill()
        self.process.wait()


@pytest.fixture
def start(tmp_path):
    started = []

    def _start(host):
        started.append(Host(host, tmp_path / f"{host}-{len(started)}"))
        return started[-1]
    yield _start
    for host in started:
        host.close()


def decide(request, case):
    """Replay only the authored intent, occurrence and prerequisite decisions."""
    return _expected_route(case, request["context"], CAPABILITIES)


def plan(host, case):
    request = host.coordinate(action="plan", task=case["task"], stack=case["stack_tokens"],
                              focus=case["expect"]["capabilities"])
    assert request["mode"] == "classification-required"
    decision = decide(request, case)
    proposal = host.coordinate(action="plan", task=case["task"], stack=case["stack_tokens"], payload=decision)
    expected = [s.get("step_id", s["capability"]) for s in decision["selections"]]
    assert (proposal["mode"], proposal["plan"]) == ("confirm", expected)
    return host.coordinate(action="plan", task=case["task"], stack=case["stack_tokens"], payload=decision, confirm=True)


def submit(host, step, checks=True):
    payload = {"outputs": {name: json.dumps({"summary": f"Fixture result of {step['capability']}.", "artifacts": [],
                                             "evidence_or_gaps": [], "next_approval_needed": False})
                           for name in step["required_outputs"]}}
    if checks:
        payload["checks"] = [{"name": name, "status": "pass", "evidence": "Fixture evidence."} for name in step["checks"]]
    return host.coordinate(action="step", map_id=step["map_id"], capability=step["step_id"], payload=payload)


def walk(host, case):
    expected = case["expect"]["capabilities"]
    step, recorded = plan(host, case), set()
    for index, name in enumerate(expected):
        assert (step["mode"], step["capability"]) == ("step", name)
        assert step["remaining_steps"] == expected[index + 1:]
        assert step["instructions"].strip() and step["required_outputs"]
        assert recorded <= set(step["recorded_outputs"]), "a later step is given what the earlier steps recorded"
        recorded |= set(step["required_outputs"])
        step = submit(host, step)
    assert step["mode"] == "completed"


def test_the_package_has_routes_of_several_capabilities_to_walk():
    assert CHAINS, "no routing case expects several different capabilities"


@pytest.mark.parametrize("case", CHAINS, ids=[case["id"] for case in CHAINS])
def test_coordinator_walks_every_expected_chain(start, case):
    walk(start("claude-code"), case)


@pytest.mark.parametrize(("case_id", "check"), [
    ("snapai-app-icon", "artwork_verified"),
    ("snapai-app-icon-preview", "prompt_previewed"),
    ("snapai-play-feature-graphic", "artwork_verified"),
    ("snapai-play-feature-graphic-preview", "prompt_previewed"),
    ("snapai-snapai-config", "configuration_reported"),
])
def test_snapai_direct_step_requests_only_the_check_for_its_operation(start, case_id, check):
    case = next(case for case in ROUTING_CASES if case["id"] == case_id)
    host = start("codex")
    task = case["task"]
    request = host.coordinate(action="plan", task=task, stack=[], focus=["muiux-brand"])
    step = host.coordinate(action="plan", task=task, stack=[], payload=decide(request, case))
    assert step["mode"] == "direct"
    assert step["capability"] == case["expect"]["capabilities"][0]
    assert step["checks"] == [check]


@pytest.mark.parametrize("host", [name for name in HOSTS if name != "claude-code"])
def test_other_hosts_walk_the_longest_chain(start, host):
    walk(start(host), LONGEST)


@pytest.mark.parametrize("host", list(HOSTS))
def test_coordinate_tool_is_what_the_skills_describe(start, host):
    tools = {tool["name"]: tool for tool in start(host).rpc("tools/list")["tools"]}
    schema = tools["coordinate"]["inputSchema"]
    assert {"plan", "resume", "step", "record", "check", "complete"} <= set(schema["properties"]["action"]["enum"])
    assert {"project", "task", "payload", "map_id", "capability", "focus", "stack", "confirm"} <= set(schema["properties"])


def test_map_is_not_completed_while_a_check_has_no_result(start):
    host = start("claude-code")
    step = plan(host, LONGEST)
    names = LONGEST["expect"]["capabilities"]
    assert any(CAPABILITIES[name].checks for name in names), "the longest chain declares no check"
    while step["mode"] == "step":
        last = step
        step = submit(host, step, checks=False)
        if step["mode"] != "step":
            break
    assert step["mode"] != "completed"
    assert "check" in host.refused(action="complete", map_id=last["map_id"]).lower()


def test_resume_returns_the_step_the_map_stopped_at(start):
    host = start("claude-code")
    first = plan(host, LONGEST)
    second = submit(host, first)
    resumed = host.coordinate(action="resume")
    assert (resumed["mode"], resumed["capability"], resumed["map_id"]) == ("step", second["capability"], first["map_id"])
    assert set(first["required_outputs"]) <= set(resumed["recorded_outputs"])


@pytest.mark.parametrize("status", ["pass", "not-tested"])
def test_mapped_reading_supersedes_the_prior_direct_brief(start, status):
    host = start("codex")
    old = {"intent_read": "brief-v1", "design_reasoning_kit": '{"mode":"not-requested"}'}
    host.coordinate(action="record", direct=True, capability="design-reasoning", payload=old)
    case = {"task": "Read the revised brief, then implement the orders view", "stack_tokens": [],
            "expect": {"status": "selected", "capabilities": ["design-reasoning", "bespoke-app-ui"], "selections": [
                {"capability": "design-reasoning", "intent": "unparalleled.intent"},
                {"capability": "bespoke-app-ui", "intent": "unparalleled.app-ui"}]}}
    step = plan(host, case)
    next_step = host.coordinate(action="step", map_id=step["map_id"], capability=step["step_id"],
                                payload={"outputs": {**old, "intent_read": "brief-v2"}, "checks": [
                                    {"name": name, "status": status, "evidence": "Fixture."} for name in step["checks"]]})
    assert next_step["recorded_outputs"]["intent_read"] == "brief-v2"
    assert host.coordinate(action="resume")["recorded_outputs"]["intent_read"] == "brief-v2"
    assert submit(host, next_step)["mode"] == "completed"
    saved = host.coordinate(action="inputs", capability="bespoke-app-ui")["recorded_outputs"]
    assert saved.get("intent_read") == ("brief-v2" if status == "pass" else None)


def test_tactile_kit_reaches_the_renderer_and_the_page(start):
    case = next(c for c in ROUTING_CASES if c["id"] == "tactile-shaders-site-en")
    host = start("codex")
    step = plan(host, case)
    kit = {"tactile_direction": "photoelastic fringes on matte ceramic, keep left third clear",
           "tactile_assets": json.dumps({"base": "plate.png", "mask": "stress.svg", "still": "still.png"})}
    assert (step["capability"], set(step["required_outputs"])) == ("tactile-visual-assets", set(kit))
    for outputs, target in [(kit, "shader-effects"), ({"shader_effect": "StressLens.tsx"}, "bespoke-website")]:
        checks = [{"name": check, "status": "pass", "evidence": "Integration fixture."} for check in step["checks"]]
        step = host.coordinate(action="step", map_id=step["map_id"], capability=step["step_id"],
                               payload={"outputs": outputs, "checks": checks})
        assert step["capability"] == target
        assert kit.items() <= step["recorded_outputs"].items()
    resumed = host.coordinate(action="resume")
    assert kit.items() <= resumed["recorded_outputs"].items()
    assert resumed["recorded_outputs"]["shader_effect"] == "StressLens.tsx"
    assert submit(host, resumed)["mode"] == "completed"


def test_reuse_an_independently_saved_kit_without_a_new_artwork_step(start):
    host = start("codex")
    kit = {"tactile_direction": "fluted satin glass", "tactile_assets": "base.png, lens.svg, still.png"}
    host.coordinate(action="record", direct=True, capability="tactile-visual-assets", payload=kit)
    for consumer in ("shader-effects", "bespoke-website", "banner-design", "visual-direction", "scroll-storytelling"):
        assert host.coordinate(action="inputs", capability=consumer)["recorded_outputs"] == kit
    assert host.coordinate(action="inputs", capability="bespoke-app-ui")["recorded_outputs"] == {}
    case = next(c for c in ROUTING_CASES if c["id"] == "shaders-edit-en")
    request = host.coordinate(action="plan", task=case["task"], stack=[], focus=["shader-effects"])
    effect = host.coordinate(action="plan", task=case["task"], stack=[], payload=decide(request, case))
    assert effect["mode"] == "direct" and effect["recorded_outputs"] == kit


@pytest.mark.parametrize(("case_id", "owner"), [
    ("tactile-kit-it", "tactile-visual-assets"),
    ("tactile-css-glint", "tactile-visual-assets"),
    ("shaders-edit-en", "shader-effects"),
    ("shaders-procedural-it", "shader-effects"),
])
def test_art_and_renderer_can_run_independently(start, case_id, owner):
    case = next(c for c in ROUTING_CASES if c["id"] == case_id)
    host = start("codex")
    task = case["task"]
    request = host.coordinate(action="plan", task=task, stack=[], focus=["muiux-bespoke-craft"])
    result = host.coordinate(action="plan", task=task, stack=[], payload=decide(request, case))
    assert (result["mode"], result["capability"]) == ("direct", owner)
    if owner == "tactile-visual-assets":
        assert ("motion_and_fallback" in result["checks"]) == (case_id == "tactile-css-glint")


def test_a_required_kit_cannot_be_omitted_from_the_webgpu_plan(start):
    case = next(c for c in ROUTING_CASES if c["id"] == "tactile-to-shaders-it")
    host = start("codex")
    task = case["task"]
    request = host.coordinate(action="plan", task=task, stack=[], focus=["muiux-bespoke-craft"])
    decision = decide(request, case)
    decision["selections"] = decision["selections"][1:]
    error = host.refused(action="plan", task=task, stack=[], payload=decision)
    assert "tactile-visual-assets" in error


@pytest.mark.parametrize(("case_id", "checks"), [
    ("bundle-dependency-it", ["dependency_tradeoff"]),
    ("bundle-compare-en", ["build_measured", "comparison_grounded", "findings_actionable"]),
])
def test_bundle_review_and_measurement_run_independently(start, case_id, checks):
    case = next(c for c in ROUTING_CASES if c["id"] == case_id)
    host = start("codex")
    task = case["task"]
    request = host.coordinate(action="plan", task=task, focus=["muiux-bundle-analysis"])
    step = host.coordinate(action="plan", task=task, payload=decide(request, case))
    assert (step["mode"], step["capability"]) == ("direct", "bundle-size-sentinel")
    assert step["checks"] == checks


def test_bundle_baseline_survives_the_intervening_edit_and_resume(start):
    case = next(c for c in ROUTING_CASES if c["id"] == "bundle-shader-before-after")
    host = start("codex")
    before = plan(host, case)
    baseline = {"bundle_report": "Production dist, saved to before.json, 42800 bytes gzip"}
    checks = [{"name": check, "status": "not-applicable" if check == "comparison_grounded" else "pass",
               "evidence": "First build only."} for check in before["checks"]]
    edit = host.coordinate(action="step", map_id=before["map_id"], capability=before["step_id"],
                           payload={"outputs": baseline, "checks": checks})
    assert edit["capability"] == "shader-effects"
    compare = submit(host, edit)
    assert compare["step_id"] == "bundle-size-sentinel#2"
    resumed = host.coordinate(action="resume")
    assert resumed["recorded_outputs"]["bundle-size-sentinel#1.bundle_report"] == baseline["bundle_report"]
    assert "shader_effect" in resumed["recorded_outputs"]
    assert submit(host, resumed)["mode"] == "completed"
