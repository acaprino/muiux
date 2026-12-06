"""Exercise the published SnapAI CLI with local image responses.

Set SNAPAI_CLI_JS to node_modules/snapai/bin/snapai.js from an installation
of the pinned version. These integration tests use Node, pytest and Pillow.
"""
import base64
import io
import json
import os
import shutil
import subprocess
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

from project_dir import PACKAGE
from store_project import ROUTING_CASES
from test_host_route import Host, plan


@pytest.fixture(scope="module")
def command():
    cli = os.environ.get("SNAPAI_CLI_JS")
    if not cli:
        pytest.skip("set SNAPAI_CLI_JS to run the SnapAI CLI integration tests")
    node = shutil.which("node")
    assert node, "Node is required for SnapAI"
    script = Path(cli).resolve(strict=True)
    manifest = json.loads((PACKAGE / "sources.json").read_bytes())
    source = next(s for s in manifest["sources"] if s["id"] == "snapai")
    dependency = next(d for d in source["runtime_deps"] if d["name"] == "snapai")
    installed = json.loads((script.parents[1] / "package.json").read_bytes())
    assert (installed["name"], installed["version"]) == ("snapai", dependency["version"])
    return [node, str(script)]


@pytest.fixture
def provider():
    image = pytest.importorskip("PIL.Image")
    calls = []

    class Images(BaseHTTPRequestHandler):
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            calls.append((self.path, self.headers.get("Authorization"), payload))
            if self.path != "/v1/images/generations":
                self.send_error(404)
                return
            status = 200
            if payload["prompt"] == "reject this fixture":
                status = 401
                result = {"error": {"message": "Fixture rejected the credential"}}
            else:
                size = tuple(map(int, payload["size"].split("x")))
                color = "green" if size[0] == size[1] else "purple"
                with io.BytesIO() as data:
                    image.new("RGB", size, color).save(data, format=payload["output_format"])
                    encoded = base64.b64encode(data.getvalue()).decode("ascii")
                result = {"data": [{"b64_json": encoded} for _ in range(payload["n"])]}
            body = json.dumps(result).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, fmt, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", 0), Images) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/v1", calls
        finally:
            server.shutdown()
            thread.join()


@pytest.fixture
def run_cli(tmp_path, command, provider):
    endpoint, _ = provider
    env = {key: os.environ[key] for key in ("PATH", "SystemRoot", "TEMP", "TMP", "LANG")
           if key in os.environ}
    env.update(HOME=str(tmp_path), USERPROFILE=str(tmp_path), OPENAI_BASE_URL=endpoint)

    def run(*args, expected_success=True, **overrides):
        result = subprocess.run([*command, *map(str, args)], cwd=tmp_path, env={**env, **overrides},
                                stdin=subprocess.DEVNULL, capture_output=True, timeout=30,
                                text=True, encoding="utf-8")
        output = result.stdout + result.stderr
        assert (result.returncode == 0) == expected_success, output
        return output

    return run


@pytest.mark.parametrize(("args", "expected"), [
    (["icon", "--raw-prompt"], ["one blue leaf", "Enhanced: no"]),
    (["icon", "--model", "banana-2", "--thinking", "max"], ["banana-2", "max"]),
    (["fg", "--app-name", "Leaflet"], ["Leaflet", "1024x500"]),
])
def test_preview_needs_no_key_or_provider_request(run_cli, provider, tmp_path, args, expected):
    output = run_cli(*args, "--prompt", "one blue leaf", "--prompt-only")
    assert all(value in output for value in expected)
    assert provider[1] == []
    assert not (tmp_path / "assets").exists()
    assert not (tmp_path / ".snapai" / "config.json").exists()


@pytest.mark.parametrize(("args", "error"), [
    (["icon", "--model", "gpt-2", "--background", "transparent"], "transparent"),
    (["icon", "--model", "banana-2", "-n", "2"], "only supports -n 1"),
    (["icon", "--output-format", "png", "--output-compression", "80"], "compression"),
    (["fg", "--logo", "missing.png"], "Logo file not found"),
    (["fg", "--output-format", "webp"], "png, jpeg"),
])
def test_invalid_requests_stop_before_generation(run_cli, provider, tmp_path, args, error):
    output = run_cli(*args, "--prompt", "one leaf", expected_success=False)
    assert error.lower() in output.lower()
    assert provider[1] == []
    assert not (tmp_path / "assets").exists()


@pytest.fixture
def codex_host(tmp_path):
    host = Host("codex", tmp_path / "host")
    try:
        yield host
    finally:
        host.close()


def record_artwork(host, step, key, prompt, paths):
    from PIL import Image

    files = []
    for path in paths:
        with Image.open(path) as image:
            files.append(dict(path=str(path), width=image.width, height=image.height, format=image.format))
    artwork = dict(mode="generate", model="gpt-image-2", prompt=prompt, files=files, notes=[])
    return host.coordinate(action="step", map_id=step["map_id"], capability=step["step_id"],
                           payload={"outputs": {key: json.dumps(artwork)},
                                    "checks": [{"name": "artwork_verified", "status": "pass",
                                                "evidence": f"Opened and inspected {len(files)} exported file(s)."}]})


def test_generated_icon_is_composited_into_play_graphic(run_cli, provider, codex_host):
    from PIL import Image

    _, calls = provider
    case = next(case for case in ROUTING_CASES if case["id"] == "snapai-icon-to-play")
    icon_step = plan(codex_host, case)
    assert icon_step["capability"] == "mobile-app-icon"
    out = codex_host.project / "artwork with spaces"
    opts = {"SNAPAI_API_KEY": "sk-fixture"}
    run_cli("icon", "--prompt", "a leaf", "--raw-prompt", "-n", "2", "--output", out, **opts)
    icons = sorted(out.glob("icon-*.png"))
    assert len(icons) == 2
    for path in icons:
        with Image.open(path) as icon:
            assert (icon.size, icon.format) == ((1024, 1024), "PNG")

    play_step = record_artwork(codex_host, icon_step, "app_icon_artwork", "a leaf", icons)
    assert play_step["capability"] == "play-feature-graphic"
    handoff = json.loads(play_step["recorded_outputs"]["app_icon_artwork"])
    logo = handoff["files"][0]["path"]
    assert Path(logo) == icons[0]
    run_cli("fg", "--prompt", "a garden", "--app-name", "Leaflet", "--logo", logo,
            "--logo-position", "right", "--output-format", "jpeg", "--output-compression", "82",
            "--output", out, **opts)
    banner, = out.glob("feature-graphic-*.jpeg")
    with Image.open(banner) as graphic:
        assert (graphic.size, graphic.format) == ((1024, 500), "JPEG")
        red, green, blue = graphic.getpixel((964, 250))
        assert green > max(red, blue) + 60
        red, green, blue = graphic.getpixel((60, 250))
        assert min(red, blue) > green + 60

    assert len(calls) == 2
    assert all((path, auth) == ("/v1/images/generations", "Bearer sk-fixture")
               for path, auth, payload in calls)
    icon_request, graphic_request = [payload for _, _, payload in calls]
    assert (icon_request["model"], icon_request["size"], icon_request["n"], icon_request["prompt"]) == (
        "gpt-image-2", "1024x1024", 2, "a leaf")
    assert graphic_request["size"] == "1280x640" and graphic_request["output_compression"] == 82
    assert "Leaflet" in graphic_request["prompt"] and str(icons[0]) not in json.dumps(graphic_request)
    completed = record_artwork(codex_host, play_step, "play_feature_artwork",
                               graphic_request["prompt"], [banner])
    assert completed["mode"] == "completed"


def test_config_precedence_and_provider_failure(run_cli, provider, tmp_path):
    _, calls = provider
    run_cli("config", "--openai-api-key", "sk-saved-1234")
    status = run_cli("config", "--show")
    assert "1234" in status and "sk-saved-1234" not in status
    args = ("icon", "--prompt", "reject this fixture", "--raw-prompt")
    for extra, env, key in [
        ([], {}, "sk-saved-1234"),
        ([], {"OPENAI_API_KEY": "sk-generic"}, "sk-generic"),
        ([], {"OPENAI_API_KEY": "sk-generic", "SNAPAI_API_KEY": "sk-specific"}, "sk-specific"),
        (["--openai-api-key", "sk-flag"], {"SNAPAI_API_KEY": "sk-specific"}, "sk-flag"),
    ]:
        output = run_cli(*args, *extra, expected_success=False, **env)
        assert "Fixture rejected the credential" in output
        assert calls[-1][1] == f"Bearer {key}"
    assert len(calls) == 4
    assert not (tmp_path / "assets").exists()
