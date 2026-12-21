"""The project files MUIUX carries beside its package, in muiux.mp (Muro's ADR-0028 and ADR-0034)."""
import json
import re
from pathlib import Path

from muro import project
from muro.cli import main
from muro.core import parse_router
from muro.sources import license_files, notice_paths

from project_dir import PACKAGE  # the project file, unpacked
DAY = re.compile(r"\d{4}-\d{2}-\d{2}")
UTC_TIME = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")
COMMIT = re.compile(r"[0-9a-f]{40}")


def load(name):
    return json.loads((PACKAGE / name).read_text(encoding="utf-8"))


def manifest():
    return load("sources.json")


def test_project_json_describes_muiux_and_its_repository():
    meta = load("project.json")
    plugin = manifest()["plugin"]
    assert project._project_json_errors(meta, plugin["slug"]) is None
    assert meta["name"] == "MUIUX" == plugin["name"]
    assert meta["slug"] == "muiux" == plugin["slug"]
    assert meta["author"] == "acaprino"
    assert meta["builtin"] is False
    assert meta["repository"] == {"url": "https://github.com/acaprino/muiux", "branch": "main",
                                  "tag_prefix": "muiux-v"}
    assert set(meta) == {"schema", "name", "slug", "version", "author", "created", "changed", "repository", "builtin", "mukade_version"}


def test_project_times_are_utc_and_created_comes_first():
    meta, runs = load("project.json"), load("history.json")["runs"]
    assert UTC_TIME.fullmatch(meta["created"]) and UTC_TIME.fullmatch(meta["changed"])
    assert meta["created"] <= meta["changed"]
    assert meta["created"] <= min(run["time"] for run in runs)


def test_records_have_the_project_schema():
    records = load("records.json")["records"]
    assert records and set(load("records.json")) == {"records"}
    assert len({record["id"] for record in records}) == len(records)
    for record in records:
        assert set(record) == {"id", "date", "subjects", "text", "author", "binding"}, record["id"]
        assert isinstance(record["id"], str) and record["id"]
        assert DAY.fullmatch(record["date"]), record["id"]
        assert isinstance(record["subjects"], list) and all(isinstance(s, str) for s in record["subjects"])
        assert len(set(record["subjects"])) == len(record["subjects"]), record["id"]
        assert record["author"] == "muro" and record["binding"] is False
        assert record["text"].strip() == record["text"] and record["text"], record["id"]


def test_a_record_that_states_a_date_has_that_date():
    for record in load("records.json")["records"]:
        stated = DAY.search(record["text"])
        if stated:
            assert record["date"] == stated.group(), record["id"]


def test_history_and_changelog_are_well_formed():
    runs = load("history.json")["runs"]
    assert runs and set(load("history.json")) == {"runs"}
    assert len({run["id"] for run in runs}) == len(runs)
    for run in runs:
        assert run["id"] == f"muiux-v{run['version']}"
        assert isinstance(run["changelog"], str) and run["changelog"].strip(), run["id"]
        assert UTC_TIME.fullmatch(run["time"]), run["id"]
        assert run["status"] == "completed", run["id"]
        assert run["pins"] and all(COMMIT.fullmatch(commit) for commit in run["pins"].values()), run["id"]
    text = (PACKAGE / "CHANGELOG.md").read_text(encoding="utf-8")
    entries = re.split(r"(?m)^# ", text)
    assert entries[0] == "" and len(entries) > 1


def test_the_package_still_validates_with_the_project_files(capsys):
    assert main(["validate", "--manifest", str(PACKAGE / "sources.json")]) == 0
    assert "OK" in capsys.readouterr().out


def fake_sources_cache(root):
    for src in manifest()["sources"]:
        snapshot = root / src["id"] / src["commit"]
        for relative in [license_files(src)[0], *notice_paths(src)]:
            target = snapshot / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(f"{src['id']}: stand-in for a pinned file\n", encoding="utf-8")
        project._seal(root, src)
    return root


def test_muro_project_pack_of_muiux_reads_back_as_a_project(tmp_path, capsys):
    mp = tmp_path / "muiux.mp"
    cache = fake_sources_cache(tmp_path / "sources")
    code = main(["project", "pack", "--manifest", str(PACKAGE / "sources.json"), "--out", str(mp),
                 "--sources-cache", str(cache)])
    assert code == 0, capsys.readouterr().err
    folder = project.unpack(mp, tmp_path / "unpacked")
    for name in ("records.json", "history.json", "CHANGELOG.md", "sources.json", "ROUTER.md"):
        assert (folder / name).read_bytes() == (PACKAGE / name).read_bytes(), name
    shown = project.info(mp, tmp_path / "cache")
    assert [item["id"] for item in shown["inputs"]] == [src["id"] for src in manifest()["sources"]]
