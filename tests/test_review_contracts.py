"""Design short-branch review contract regressions for MUIUX."""
import shutil

import pytest

from muro.runtime import Coordinator
from routing_helpers import copy_delivery, copy_prompts

from project_dir import PACKAGE  # the project file, unpacked


@pytest.fixture
def package(tmp_path):
    target = tmp_path / "package"
    target.mkdir()
    shutil.copytree(PACKAGE / "capabilities", target / "capabilities")
    for name in ("ROUTER.md", "sources.json"):
        shutil.copy2(PACKAGE / name, target / name)
    copy_delivery(target, PACKAGE)
    copy_prompts(target)
    return target


CASES = [
    ("visual-direction", "ui.visual-direction", "palette_applied", set(),
     "Only a written direction is requested; no page or rendered backgrounds."),
    ("visual-direction", "ui.visual-direction", "single_primary_action", set(),
     "A company homepage explicitly serves multiple audiences and actions, as behavior step 1 permits."),
    ("css-scroll", "ui.scroll-animation", "pin_stable_css", {"stack:css-only"},
     "Only an opacity reveal follows scrolling; no sticky element or pinning exists."),
]


def start(coordinator, name, intent, stack, task):
    task += " Then measure the palette colours."
    context = coordinator.propose(task, stack)["context"]
    route = {**context, "status": "selected", "questions": [], "reason": "Authored review regression fixture.",
             "selections": [{"capability": name, "intent": intent, "reason": "The first requested artifact."},
                            {"capability": "color-critique", "intent": "ui.color-critique",
                             "reason": "The separately requested subsequent check."}]}
    proposal = coordinator.propose(task, stack, classification=route)
    return coordinator.confirm(task, proposal["plan"], stack, classification=route)


@pytest.mark.parametrize("name,intent,check,stack,task", CASES)
def test_supported_short_branches_record_inapplicable_checks_honestly(package, tmp_path, name, intent, check, stack, task):
    coordinator = Coordinator(package, tmp_path / "consumer")
    step = start(coordinator, name, intent, stack, task)
    assert check in step["check_conditions"]
    result = coordinator.record_check({"name": check, "status": "not-applicable", "evidence": task},
                                      step["map_id"], name)
    assert result["effective_checks"][name][check] == "not-applicable"
    assert result["results"][-1]["evidence"] == task
    assert Coordinator(package, tmp_path / "consumer").resume()["map_id"] == step["map_id"]
