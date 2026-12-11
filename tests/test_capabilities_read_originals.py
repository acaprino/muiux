"""Every MUIUX capability keeps the substance of its sources and points to their originals (ADR-0017)."""
import re
from pathlib import Path

import pytest

from muro.release import build_release

from project_dir import PACKAGE  # the project file, unpacked
CAPABILITIES = sorted((PACKAGE / "capabilities").glob("*.md"))
ALIAS = re.compile(r"`(<[A-Z]{2,3}>|\$[A-Z]{2,3})`(?: below)?(?: stands)? (?:is|for) `(<package_root>/scripts/[^`]+)`")
NAMED = re.compile(r"<package_root>/scripts/([A-Za-z0-9_.{}*/-]+)")


def packaged_paths(text):
    for alias, target in ALIAS.findall(text):
        text = text.replace(alias + "/", target + "/").replace("`" + alias + "`", "`" + target + "`")
    return {path.rstrip("./") for path in NAMED.findall(text)}


def test_all_capabilities_are_covered():
    assert len(CAPABILITIES) == 41


@pytest.mark.parametrize("path", CAPABILITIES, ids=lambda p: p.stem)
def test_capability_records_its_changes_and_no_longer_claims_a_restatement(path):
    body, _, sources = path.read_text(encoding="utf-8").partition("\n## Sources")
    assert "- Changes for coexistence (ADR-0017):" in sources
    lowered = (body + sources).lower()
    for stale in ("restated here, not copied", "restated in this body", "read at intake only and not packaged",
                  "intake-only provenance", "original skill files are intake-only"):
        assert stale not in lowered
    if path.stem != "css-scroll":
        assert packaged_paths(body), "the body names no packaged original"
        assert "wins" in body


@pytest.fixture(scope="module")
def release(tmp_path_factory):
    return build_release(PACKAGE / "sources.json", PACKAGE, tmp_path_factory.mktemp("originals") / "out")


def test_every_packaged_original_a_body_names_is_in_the_release(release):
    missing = []
    for path in CAPABILITIES:
        for named in sorted(packaged_paths(path.read_text(encoding="utf-8"))):
            if any(mark in named for mark in "{}*<"):
                continue
            if not (release / "scripts" / named).exists():
                missing.append(f"{path.stem}: scripts/{named}")
    assert not missing, missing
    assert (release / "scripts/claude-design-system-prompt/claude/system-prompt.md").is_file()
    # make-a-deck.md is intake-only (HTML decks moved to mxplain) and must not be shipped.
    assert not (release / "scripts/claude-design-system-prompt/claude/skills/make-a-deck.md").exists()
    # ux-flow-designer & ui-ux-pro-max brand/banner helpers travel; install-commands.md stays intake-only.
    assert (release / "scripts/ux-flow-designer/SKILL.source.md").is_file()
    assert not (release / "scripts/ux-flow-designer/references/install-commands.md").exists()
    assert (release / "scripts/ui-ux-pro-max/.claude/skills/brand/SKILL.source.md").is_file()
    assert (release / "scripts/ui-ux-pro-max/.claude/skills/banner-design/SKILL.source.md").is_file()
    assert (release / "scripts/ui-ux-pro-max/.claude/skills/design-system/scripts/generate-tokens.cjs").is_file()
