"""Execute the MUIUX integration layer with the actual exported Node and WASM engines."""
import json
import subprocess

import pytest

from project_dir import PACKAGE

PLUGIN = PACKAGE / "release" / "muiux"
TOOLS = PLUGIN / "capabilities" / "tools"
UP = PLUGIN / "scripts" / "unparalleled" / ".agents" / "skills" / "unparalleled"
BUILD = TOOLS / "build-kit.mjs"
AUDIT = TOOLS / "check-design.mjs"


def run(cwd, script, *args, status=0):
    result = subprocess.run(["node", str(script), *args], cwd=cwd, text=True, capture_output=True, timeout=30)
    assert result.returncode == status, (result.stderr, result.stdout)
    return result.stdout


@pytest.fixture
def ledger(tmp_path):
    steps = ["Intent", "Color", "Contrast", "Brightness", "Typography", "Rhythm", "Negative space", "Motion", "Voice"]
    path = tmp_path / "ledger.md"
    path.write_text("".join(
        f"## {index}. {title}\nEngine: fixture\nDecision: {index} steps\nBecause: test brief\nCheck: fixture\n"
        for index, title in enumerate(steps, 1)
    ), encoding="utf-8")
    return path


def test_raw_wada_roles_reach_the_specimen_and_keep_attribution(tmp_path, ledger):
    palette = run(tmp_path, UP / "scripts" / "palette-library.mjs", "adapt", "2", "--theme", "dark", "--json")
    (tmp_path / "palette.json").write_text(palette, encoding="utf-8")
    run(tmp_path, BUILD, "Dark orders", "--ledger", str(ledger), "--colors", "palette.json", "--out-dir", "result")
    kit = json.loads((tmp_path / "result/brandkit.json").read_bytes())
    css = (tmp_path / "result/tokens.css").read_text(encoding="utf-8")
    assert kit["color"]["source"] == "Wada combination 2"
    assert kit["color"]["certificate_status"] == "uncertified"
    assert kit["color"]["theme"] == "dark"
    assert kit["color"]["roles"]["ground"] == "#05131e"
    assert "--color-accent: #f99d1b;" in css and "[object Object]" not in css
    assert set(kit["audit_expect"]["colors"]) == set(kit["color"]["roles"].values())
    output = run(tmp_path, AUDIT, "--css", "result/tokens.css", "--expect", "result/brandkit.json", "--json")
    assert json.loads(output)["layout"]["captured"] is False


@pytest.mark.parametrize("roles", [
    [], {}, None, {"ink": {"hex": "#123456"}}, {"ink": "#000; color: red"},
    {"on_primary": "#abc", "on-primary": "#def"},
    [{"role": "ground", "hex": "#fff"}, {"role": "ground", "hex": "#000"}],
    [{"role": "ground", "hex": "#fff"}, {"role": "text", "hex": "#eee"}],
])
def test_bad_palette_does_not_replace_a_previous_kit(tmp_path, ledger, roles):
    (tmp_path / "palette.json").write_text(json.dumps({"roles": roles}), encoding="utf-8")
    (tmp_path / "tokens.css").write_bytes(b"old")
    run(tmp_path, BUILD, "Test", "--ledger", str(ledger), "--colors", "palette.json", status=3)
    assert (tmp_path / "tokens.css").read_bytes() == b"old"
    assert not (tmp_path / "brandkit.json").exists()


def test_no_colors_cannot_be_a_successful_specimen(tmp_path, ledger):
    run(tmp_path, BUILD, "Test", "--ledger", str(ledger), status=3)
    data = {"schema": "unparalleled-brandkit/1", "color": {"roles": {}}, "audit_expect": {"colors": []}}
    (tmp_path / "kit.json").write_text(json.dumps(data), encoding="utf-8")
    run(tmp_path, AUDIT, ".", "--expect", "kit.json", status=3)


def test_native_color_map_and_certificate_survive(tmp_path, ledger):
    data = {"roles": {"background": "#fff", "on_background": "#111"}, "certificate": {"status": "verified"}}
    (tmp_path / "colors.json").write_text(json.dumps(data), encoding="utf-8")
    run(tmp_path, BUILD, "Test", "--ledger", str(ledger), "--colors", "colors.json")
    color = json.loads((tmp_path / "brandkit.json").read_bytes())["color"]
    assert color["certificate_status"] == "verified" and color["roles"] == data["roles"]
    assert "--color-on-background: #111;" in (tmp_path / "tokens.css").read_text(encoding="utf-8")


def test_capture_overflow_changes_verdict_without_changing_wasm_counts(tmp_path):
    finding = {"kind": "horizontal-overflow", "detail": "Page is 760px wide in a 390px viewport."}
    report = {"viewports": {"phone": {"width": 390, "height": 844, "findings": [finding], "errors": []}}}
    (tmp_path / "report.json").write_text(json.dumps(report), encoding="utf-8")
    args = ["--capture", "report.json", "--json"]
    raw = json.loads(run(tmp_path, UP / "scripts/audit.mjs", *args))
    combined = json.loads(run(tmp_path, AUDIT, *args, "--strict", "--out", "out.json", status=2))
    assert combined == json.loads((tmp_path / "out.json").read_bytes())
    assert combined["wasm_verdict"] == raw["verdict"]
    assert combined["counts"] == raw["counts"]
    assert combined["verdict"] == "FAIL"
    assert combined["layout"]["issues"] == [dict(finding, name="phone", width=390)]


def test_empty_capture_and_implicit_navigation_are_rejected(tmp_path):
    (tmp_path / "report.json").write_text('{"viewports": {}}', encoding="utf-8")
    run(tmp_path, AUDIT, "--capture", "report.json", status=3)
    run(tmp_path, AUDIT, "--capture", "report.json", "--action", "button", status=3)
