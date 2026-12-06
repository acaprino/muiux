"""Integration contract for UI UX Pro Max (design-guidance, brand-identity and banner-design)."""
import json
import shutil
from pathlib import Path

import pytest

from muro import check_sources, parse_capabilities, parse_router
from muro.delivery import validate_delivery
from muro.entries import validate_entries
from muro.runtime import Coordinator
from routing_helpers import ROOT, decision

from project_dir import PACKAGE  # the project file, unpacked
COMMIT = "6bebbb93e759b849b259e86804f1b281aacd3ddc"


@pytest.fixture
def coordinator(tmp_path):
    package = tmp_path / "package"
    package.mkdir()
    shutil.copytree(PACKAGE / "capabilities", package / "capabilities")
    shutil.copytree(ROOT / "prompts", package / "prompts")
    for name in ("ROUTER.md", "sources.json", "delivery.json"):
        shutil.copy2(PACKAGE / name, package / name)
    return Coordinator(package, tmp_path / "consumer")


def test_ui_ux_pro_max_manifest_is_mit_and_scoped():
    manifest = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))
    src = next(s for s in manifest["sources"] if s["id"] == "ui-ux-pro-max")
    assert src["commit"] == COMMIT and src["pin"] == "static" and "release" not in src
    assert src["license"] == "MIT"
    assert src["copyright"] == "Copyright (c) 2024 Next Level Builder"
    for path in (
        "src/ui-ux-pro-max/scripts/search.py",
        "src/ui-ux-pro-max/scripts/core.py",
        "src/ui-ux-pro-max/scripts/design_system.py",
        "src/ui-ux-pro-max/scripts/preview.py",
        "src/ui-ux-pro-max/data/**",
        ".claude/skills/banner-design/SKILL.md",
        ".claude/skills/banner-design/references/banner-sizes-and-styles.md",
        ".claude/skills/brand/SKILL.md",
        ".claude/skills/brand/references/**",
        ".claude/skills/brand/scripts/sync-brand-to-tokens.cjs",
        ".claude/skills/design-system/scripts/generate-tokens.cjs",
    ):
        assert path in src["selected_paths"], path
    assert {"ui-ux-pro-max", "brand", "banner-design"} <= set(manifest["plugin"]["replaces"])
    assert src["intake"]["goal"]


def test_design_guidance_contains_bounded_local_search():
    caps = {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}
    guidance = caps["design-guidance"]
    assert guidance.outputs == ["design_candidates", "stack_guidance"]
    assert "<package_root>/scripts/ui-ux-pro-max/scripts/search.py" in guidance.body
    assert "--design-system" in guidance.body
    assert "`--force` needs the user's explicit authorization" in guidance.body
    assert "ui-ux-pro-max" in guidance.body
    assert any(row.id == "design-guidance" for row in parse_router(PACKAGE / "ROUTER.md"))
    assert "search.py" not in caps["visual-direction"].body
    assert "design_candidates" not in caps["visual-direction"].outputs


def test_brand_identity_and_banner_design_contracts(coordinator):
    caps = {cap.id: cap for cap in parse_capabilities(PACKAGE / "capabilities")}
    rows = {row.id: row for row in parse_router(PACKAGE / "ROUTER.md")}

    brand = caps["brand-identity"]
    assert brand.role == rows["brand-identity"].role == "brand-identity"
    assert [i["id"] for i in brand.intents] == ["ui.brand-guidelines", "ui.brand-audit"]
    assert brand.outputs == ["brand_guidelines", "brand_tokens", "brand_audit"]
    assert "existing_tokens_protected" in brand.check_conditions
    assert "sync-brand-to-tokens.cjs" in brand.body and "generate-tokens.cjs" in brand.body
    assert "never rewrites `DESIGN.md`" in brand.body

    banner = caps["banner-design"]
    assert banner.role == rows["banner-design"].role == "banner-design"
    assert [i["id"] for i in banner.intents] == ["ui.banner-design"]
    assert banner.outputs == ["banner_directions", "banner_assets"]
    assert {"brand_guidelines", "brand_tokens", "design_file"} <= set(banner.reads)
    assert "banner-sizes-and-styles.md" in banner.body and "70–80%" in banner.body

    entries = json.loads((PACKAGE / "entries.json").read_text(encoding="utf-8"))
    assert validate_entries(entries, list(caps.values()), json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))["plugin"]) == []
    entry = next(e for e in entries["entries"] if e["name"] == "muiux-brand")
    assert {"brand-identity", "banner-design"} <= set(entry["capabilities"])
    assert {"brand", "banner-design"} <= set(entry["absorbs"])

    dl = json.loads((PACKAGE / "delivery.json").read_text(encoding="utf-8"))
    mine = [d for d in dl["decisions"] if d["source"] == "ui-ux-pro-max"]
    assert validate_delivery({"decisions": mine}, [caps["design-guidance"], brand, banner], {"ui-ux-pro-max"}) == []

    # Fixture routing check for brand -> banner sequence
    task = "Definisci docs/brand-guidelines.md e crea 3 varianti banner LinkedIn 1584x396."
    ans = decision(coordinator, task, ["brand-identity", "banner-design"])
    ans["selections"][0]["intent"] = "ui.brand-guidelines"
    plan = coordinator.propose(task, set(), classification=ans)
    assert plan == {"mode": "confirm", "task": task, "plan": ["brand-identity", "banner-design"]}


def test_live_ui_ux_pro_max_source_passes_license_gate():
    manifest = json.loads((PACKAGE / "sources.json").read_text(encoding="utf-8"))
    src = next(s for s in manifest["sources"] if s["id"] == "ui-ux-pro-max")
    assert check_sources({"sources": [src]}, PACKAGE) == []
