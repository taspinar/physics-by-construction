"""The classes of the completion audit and what it may declare (F112, Issue #151).

The sources of the repository are read once; every rule has a case, made from
them by one change, that fails or changes the class."""

import json
import re
from collections import Counter
from dataclasses import replace

import pytest
import yaml
from support.paths import REPO_ROOT, SITE_SOURCE

from pbc.authoring import completion
from pbc.authoring.completion import (
    FILLED,
    GATED,
    OUTSTANDING,
    REMOVED,
    Gate,
    classify,
    declaration,
    indicators,
)
from pbc.authoring.path import Curriculum, read_lessons

ROADMAP = (REPO_ROOT / completion.ROADMAP).read_text(encoding="utf-8")
REQUIREMENTS = (REPO_ROOT / completion.REQUIREMENTS).read_text(encoding="utf-8")
CURRICULUM = Curriculum.read(SITE_SOURCE)
REFERENCE = completion.reference_slots(ROADMAP)
DECISIONS = completion.requirements_decisions(REQUIREMENTS)


@pytest.fixture(scope="module")
def lessons():
    return read_lessons(SITE_SOURCE)


def without(lessons, *labels: str):
    return [lesson for lesson in lessons if lesson.slot not in labels]


def without_slot(label: str) -> Curriculum:
    slots = tuple(slot for slot in CURRICULUM.slots if slot.label != label)
    return replace(CURRICULUM, slots=slots)


def removed(label: str) -> completion.Reference:
    """The row of ``label`` once requirements decision 99 removed the slot."""
    return REFERENCE[label]._replace(status="Removed by requirements decision 99")


def class_of(records, label: str) -> str:
    (record,) = [record for record in records if record.label == label]
    return record.slot_class


# --- The classes ----------------------------------------------------------------


def test_every_core_slot_has_one_class_and_the_classes_add_up_to_116(lessons):
    records = classify(CURRICULUM, lessons, {}, REFERENCE, DECISIONS)
    data = yaml.safe_load((SITE_SOURCE / "curriculum.yaml").read_text("utf-8"))
    core = [s["label"] for s in data["slots"] if not s.get("extension", False)]
    assert sorted(record.label for record in records) == sorted(core)
    numbers = indicators(records, set(), {})["reconciliation"]
    assert sum(numbers["classes"].values()) == numbers["denominator"] == 116


def test_the_reference_holds_the_slots_that_the_headings_of_the_roadmap_count():
    stated = re.findall(r"^### Part (?:A|B core), (\d+) slots$", ROADMAP, re.MULTILINE)
    assert [int(n) for n in stated] == [81, 34]
    assert len(REFERENCE) == 81 + 34 + 1


def test_a_slot_without_a_lesson_is_outstanding(lessons):
    records = classify(CURRICULUM, without(lessons, "M1"), {}, REFERENCE, DECISIONS)
    assert class_of(records, "M1") == OUTSTANDING
    # A lab too: only a recorded gate decision makes it gated.
    records = classify(CURRICULUM, without(lessons, "EM7"), {}, REFERENCE, DECISIONS)
    assert class_of(records, "EM7") == OUTSTANDING


def card(slot: str, value: str = "defer", dossier: str = "docs/datasets/README.md"):
    return {"decision": {"value": value, "slot": slot}, "dossier": dossier}


def test_a_lab_whose_gate_deferred_or_rejected_is_gated_with_its_dossier(lessons):
    for value, outcome in (("defer", "deferred"), ("reject", "rejected")):
        cards = {"a-dataset": card("EM7", value)}
        gates = completion.read_gates(cards, CURRICULUM, REPO_ROOT)
        left = without(lessons, "EM7")
        records = classify(CURRICULUM, left, gates, REFERENCE, DECISIONS)
        (record,) = [r for r in records if r.label == "EM7"]
        assert (record.slot_class, record.evidence) == (
            GATED,
            "docs/datasets/README.md",
        )
        found = indicators(records, set(), gates)
        assert found["labs"][outcome] == 1 and found["labs"]["published"] == 15


def test_a_gate_without_a_dossier_or_for_a_slot_that_is_no_lab_fails():
    for dossier in ("", "docs/datasets/none.md"):
        with pytest.raises(ValueError, match="without a dossier"):
            completion.read_gates(
                {"a-dataset": card("EM7", dossier=dossier)}, CURRICULUM, REPO_ROOT
            )
    with pytest.raises(ValueError, match="is no lab"):
        completion.read_gates({"a-dataset": card("M1")}, CURRICULUM, REPO_ROOT)


def test_a_go_or_a_survey_card_gates_nothing():
    cards = {"a": card("EM7", "go"), "b": card("EM7", "survey-only")}
    assert completion.read_gates(cards, CURRICULUM, REPO_ROOT) == {}


def test_a_slot_that_left_the_curriculum_file_is_outstanding_without_a_decision(
    lessons,
):
    left = without(lessons, "M1")
    records = classify(without_slot("M1"), left, {}, REFERENCE, DECISIONS)
    assert len(records) == 116
    assert class_of(records, "M1") == OUTSTANDING


def test_a_slot_is_removed_only_by_a_decision_that_names_it(lessons):
    left = without(lessons, "M1")
    said = {**REFERENCE, "M1": removed("M1")}
    named = {**DECISIONS, 99: "**A decision.** The slot M1 is removed."}
    records = classify(without_slot("M1"), left, {}, said, named)
    assert class_of(records, "M1") == REMOVED
    for decisions in (DECISIONS, {**DECISIONS, 99: "**It removes M10.**"}):
        with pytest.raises(ValueError, match="does not name it"):
            classify(without_slot("M1"), left, {}, said, decisions)
    with pytest.raises(ValueError, match="the curriculum has it"):
        classify(CURRICULUM, lessons, {}, said, named)


def test_a_designated_lab_that_left_the_curriculum_is_still_reported(lessons):
    """It keeps its place among the sixteen, with an explicit outcome."""
    left = without(lessons, "EM7")
    said = {**REFERENCE, "EM7": removed("EM7")}
    named = {**DECISIONS, 99: "**A decision.** The slot EM7 is removed."}
    for reference, decisions, outcome in (
        (REFERENCE, DECISIONS, OUTSTANDING),
        (said, named, REMOVED),
    ):
        records = classify(without_slot("EM7"), left, {}, reference, decisions)
        labs = indicators(records, set(), {})["labs"]
        assert labs["designated"] == 16
        assert labs["published"] == 15 and labs[outcome] == 1
        cards = completion.load_cards(REPO_ROOT / completion.REGISTRY)
        rows = completion.lab_records(REPO_ROOT, records, {}, cards)
        assert len(rows) == 16
        (row,) = [row for row in rows if row["slot"] == "EM7"]
        assert row == {"slot": "EM7", "outcome": outcome, "lesson": "", "datasets": []}


def test_a_lab_that_the_curriculum_calls_a_lesson_fails(lessons):
    slots = tuple(
        replace(slot, kind="lesson") if slot.label == "EM7" else slot
        for slot in CURRICULUM.slots
    )
    with pytest.raises(ValueError, match="whether EM7 is a lab"):
        classify(replace(CURRICULUM, slots=slots), lessons, {}, REFERENCE, DECISIONS)


def test_a_core_slot_that_the_roadmap_does_not_map_fails(lessons):
    reference = {k: v for k, v in REFERENCE.items() if k != "M1"}
    with pytest.raises(ValueError, match="M1 is not in"):
        classify(CURRICULUM, lessons, {}, reference, DECISIONS)


# --- What may be declared -------------------------------------------------------


def test_complete_is_written_only_when_no_slot_is_outstanding(lessons):
    whole = classify(CURRICULUM, lessons, {}, REFERENCE, DECISIONS)
    for record in whole:
        changed = [
            replace(r, slot_class=OUTSTANDING) if r is record else r for r in whole
        ]
        text = declaration(indicators(changed, set(), {}))
        assert "complete" not in text and "1 of 116" in text


def test_a_gated_or_unfinished_slot_is_never_counted_as_published(lessons):
    gates = {"EM7": Gate("a-dataset", "defer", "docs/datasets/README.md")}
    left = without(lessons, "EM7")
    records = classify(CURRICULUM, left, gates, REFERENCE, DECISIONS)
    classes = Counter(record.slot_class for record in records)
    found = indicators(records, {"kinematics"}, gates)
    assert found["reconciliation"]["reconciled"]
    # One slot is gated; the lesson of another has an open finding.
    assert found["published_coverage"] == {
        "numerator": classes[FILLED] - 1,
        "denominator": 116,
    }
    assert not found["fully_published"]
    assert "is complete: no core slot" in declaration(found)
    assert "not fully published" in declaration(found)


def test_an_open_row_of_the_register_counts_against_the_lessons_it_names(lessons):
    def names(status: str, path: str) -> set[str]:
        row = {"status": status, "path": path}
        return completion.lessons_with_open_findings([row], lessons)

    kinematics = "mechanics/01-kinematics-as-a-program"
    assert names("closed", kinematics) == names("deferred", kinematics) == set()
    assert names("accepted", kinematics) == {"kinematics"}
    two = "01-kinematics-as-a-program;02-newtons-laws"
    assert names("implemented", two) == {"kinematics", "newtons-laws"}
    assert len(names("accepted", "-")) == len(lessons)


# --- The labs and the two files -------------------------------------------------


def test_a_published_lab_needs_its_card_its_dossier_and_a_claim():
    name = "nist-numisheet-dp980"
    cards = {name: yaml.safe_load((REPO_ROOT / f"data/registry/{name}.yaml").open())}
    dataset = {"id": name, "decision": "go", "dossier": cards[name]["dossier"]}

    def found(*datasets: dict) -> list[str]:
        lab = {"slot": "MAT6", "outcome": "published", "datasets": list(datasets)}
        return completion.lab_problems(REPO_ROOT, [lab], cards)

    assert found({**dataset, "claims": 1}) == []
    assert found() == ["MAT6: the page shows no data card"]
    assert "no claim" in found({**dataset, "claims": 0})[0]
    assert "no dossier" in found({**dataset, "claims": 1, "dossier": None})[0]
    assert "no go" in found({**dataset, "claims": 1, "decision": "defer"})[0]
    assert "no card" in found({**dataset, "claims": 1, "id": "other"})[0]


def test_the_summary_and_the_report_are_what_the_sources_give():
    assert completion.problems(REPO_ROOT) == []


def test_a_changed_summary_or_report_is_named(tmp_path):
    for path in ("site", "data", "docs"):
        (tmp_path / path).symlink_to(REPO_ROOT / path)
    (tmp_path / "docs").unlink()
    (tmp_path / "docs").mkdir()
    for entry in (REPO_ROOT / "docs").iterdir():
        if entry.name not in ("release-readiness.md", "reviews"):
            (tmp_path / "docs" / entry.name).symlink_to(entry)
    reviews = tmp_path / "docs" / "reviews"
    (reviews / "f112").mkdir(parents=True)
    (reviews / "f160-register").symlink_to(REPO_ROOT / "docs/reviews/f160-register")
    recorded = json.loads((REPO_ROOT / completion.SUMMARY).read_text("utf-8"))
    recorded["slots"][0]["slot_class"] = OUTSTANDING
    (tmp_path / completion.SUMMARY).write_text(json.dumps(recorded), encoding="utf-8")
    report = (REPO_ROOT / completion.REPORT).read_text(encoding="utf-8")
    changed = report.replace("| Class: outstanding | 0 |", "| Class: outstanding | 1 |")
    assert changed != report
    (tmp_path / completion.REPORT).write_text(changed, encoding="utf-8")
    found = completion.problems(tmp_path)
    assert len(found) == 2
    assert "slots differ" in found[0] and "region differs" in found[1]
