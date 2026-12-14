"""Exercise the local analyzer shipped inside the Codex adapter."""
import json
import subprocess
import sys

import pytest

from store_project import RELEASE


SOURCE = RELEASE / "adapters/codex/skills/muiux/scripts/bundle-size-sentinel"
SKILL = SOURCE / "bundle-size-sentinel/skills/bundle-size-sentinel"


def report(build, *options):
    return subprocess.run([sys.executable, SKILL / "scripts/bundle_report.py", build, *options],
                          text=True, capture_output=True, timeout=15)


def test_compare_two_builds_with_changed_chunk_names(tmp_path):
    build = tmp_path / "build output"
    assets = build / "assets"
    assets.mkdir(parents=True)
    (assets / "app.1.js").write_bytes(bytes(range(256)))
    (assets / "app.js.map").write_bytes(b"{}")
    (build / "theme.css").write_bytes(b"body{}")
    before = tmp_path / "before.json"
    result = report(build, "--json", before, "--top", "1")
    assert result.returncode == 0, result.stderr
    assert "app.1.js" in result.stdout and "theme.css" not in result.stdout
    sizes = json.loads(before.read_text())
    assert set(sizes) == {str((assets / "app.1.js").relative_to(build)), "theme.css"}
    assert sizes["theme.css"] == {"raw": 6, "gzip": 26}

    (assets / "app.1.js").rename(assets / "app.2.mjs")
    result = report(build, "--compare", before)
    assert result.returncode == 0, result.stderr
    assert "app.2.mjs" in result.stdout and "app.1.js" in result.stdout
    assert "Change vs previous: +0.0 KB gzip" in result.stdout


@pytest.mark.parametrize("exists", [False, True], ids=["missing", "empty"])
def test_unavailable_build_does_not_replace_baseline(tmp_path, exists):
    build = tmp_path / "dist"
    if exists:
        build.mkdir()
    before = tmp_path / "before.json"
    before.write_text("{}")
    result = report(build, "--json", before)
    assert result.returncode != 0 and str(build) in result.stderr
    assert before.read_text() == "{}"
