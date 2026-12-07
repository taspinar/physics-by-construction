"""The experiment of the capstone "System Discovery Lab" (agents-llm 27,
slot MD10, F148 part 3, Issue #642): every claim of the page is asserted
here as the page states it, the counts it shows are those of the committed
results files, the sessions it runs agree with the registered sessions of
the same seed where they are reproducible on every platform, and the
registered results are read, never written."""

import hashlib
from pathlib import Path

import pytest
import yaml
from support.experiments import assert_the_page_and_the_results_agree, run_entry_point
from support.figures import dataset_figures

from pbc.electromagnetism.experiments import system_discovery_lab as md10

MODULE = "pbc.electromagnetism.experiments.system_discovery_lab"
PAGE = "agents-llm/27-system-discovery-lab"
RESULT_DIRECTORIES = (md10.PART_1, md10.PART_2A, md10.PART_2B)


def committed_digests() -> dict[Path, str]:
    return {
        path: hashlib.sha256(path.read_bytes()).hexdigest()
        for directory in RESULT_DIRECTORIES
        for path in sorted(directory.iterdir())
        if path.is_file()
    }


@pytest.fixture(scope="module")
def before() -> dict[Path, str]:
    return committed_digests()


@pytest.fixture(scope="module")
def results(before, tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, dict]:
    directory = tmp_path_factory.mktemp("system-discovery-lab")
    return directory, run_entry_point(MODULE, directory)


def rows(results, name):
    return results[1]["tables"][name]["rows"]


def numbers(results):
    return results[1]["numbers"]


def test_the_command_writes_what_the_page_shows(results):
    assert_the_page_and_the_results_agree(PAGE, *results)


def test_the_registered_results_are_read_and_never_written(results, before):
    """The page runs no registered command into the committed directories:
    every file is byte-identical after the run, and each is the file its
    manifest names."""
    assert committed_digests() == before
    for directory in RESULT_DIRECTORIES:
        manifest = yaml.safe_load((directory / "manifest.yaml").read_text())
        for name, entry in manifest["files"].items():
            assert before[directory / name] == entry["sha256"], name


def test_the_sessions_reproducible_everywhere_agree_with_the_registered_ones(
    results,
):
    """Claim 'sessions-now': C2a, U1, and C1 (no F4 among their candidates)
    give the outcome of their registered session of seed 1."""
    assert numbers(results)["same-as-registered"] == "C2a, U1, C1"
    table = {r[1]: r for r in rows(results, "sessions-now")}
    for key in ("C2a", "U1", "C1", "R2"):
        assert table[key][3] == table[key][6], key


def test_the_decided_session_stops_early_and_probes_nothing_withheld(results):
    """Claim 'sessions-now decided-fits'."""
    found = numbers(results)
    assert found["decided-outcome"] == "decided (F2)"
    assert int(found["decided-readings"]) < int(found["decided-budget"])
    assert found["withheld-probed"] == "0"
    fits = {r[0]: r for r in rows(results, "decided-fits")}
    assert fits["F2"][3] == "yes" and fits["F1"][3] == "no"


def test_the_equivalent_networks_are_not_distinguishable_until_the_second_node(
    results,
):
    """Claim 'sessions-now fig-equivalent-networks': U1 ends not
    distinguishable with F5a and F5b, its structural measure below its
    limit; C1 decides F5a with the internal node; at the terminal the two
    networks differ only by rounding."""
    found = numbers(results)
    assert found["u1-outcome"].startswith(
        "not distinguishable by the allowed measurements {F5a, F5b}"
    )
    assert found["u1-delta-struct"] == f"below {md10.ROUND_OFF_DELTA:.0e}"
    assert float(found["u1-structural-limit"]) > md10.ROUND_OFF_DELTA
    assert found["c1-outcome"] == "decided (F5a)"
    assert found["terminal-difference"] == f"below {md10.ROUND_OFF_SE:.0e}"
    assert float(found["internal-difference"].replace(",", "")) > 100


def test_the_controls_are_the_registered_counts(results):
    """Claim 'controls': 23 of 25 entries pass (C3 fails at one coupling
    and has no requirement at another), nothing withheld was probed."""
    found = numbers(results)
    assert (found["controls-entries"], found["controls-passed"]) == ("25", "23")
    assert found["controls-probed"] == "0"
    table = {r[0]: r for r in rows(results, "controls")}
    assert all(r[5] == "passed" for k, r in table.items() if k != "C3")
    assert table["C3"][5] == "failed at 1, not banded at 1"


def test_c3_fails_in_its_upper_band(results):
    """Claim 'controls fig-discriminability': at the failed coupling the
    decided count is below the registered 38, and D_truth there is above
    lambda_up."""
    found = numbers(results)
    assert int(found["c3-failed-decided"]) < int(found["correct-at-least"])
    assert (found["c3-failed-decided"], found["c3-failed-outside"]) == ("32", "6")
    assert found["c3-failed-inconclusive"] == "2"
    series = md10.c3_series(md10.registered()["controls"])
    at = [f"{k:.4f}" for k in series["k"]].index(found["c3-failed-k"])
    assert series["band"][at] == "upper"
    assert series["d_truth"][at] > series["lambda_up"]


def test_the_comparison_hypothesis_is_not_supported(results):
    """Claim 'comparison'."""
    found = numbers(results)
    assert found["supported"] == "not supported"
    assert int(found["n-plus"]) < int(found["n-minus"])
    assert float(found["p"]) > 0.05


def test_every_record_is_outside_the_family_under_the_outcome_of_record(results):
    """Claim 'recorded recorded-fits': (i) ends outside the family on R1 to
    R3, and the frozen best member fails its withheld evaluation each time;
    R2 run now agrees."""
    found = numbers(results)
    assert found["records"] == found["records-outside"] == "4"
    assert found["records-best"] == "F0 and F4"
    record = [r for r in rows(results, "recorded") if r[1].startswith("(i)")]
    assert len(record) == 4
    assert all(r[2] == "outside the family" for r in record)
    assert all(r[3].endswith("failed") for r in record)
    assert all(r[3] == "no" for r in rows(results, "recorded-fits"))
    assert float(found["r2-d2"].replace(",", "")) > float(found["r2-limit"])


def test_the_thermal_transfer_is_shown_as_computed(results):
    """Claim 'thermal': both scenarios decided for the right structure in
    every session; every withheld setting passes in every session except
    TH-a's oscillation of 240 s (38 passed, 2 failed) and its hot start
    (40 failed). Every row of the table is asserted."""
    found = numbers(results)
    assert found["seeds"] == "40"
    assert found["hot-failed"] == "40"
    assert found["tha-failed-setting"] == "oscillation of period 240 s"
    assert (found["tha-240-passed"], found["tha-240-failed"]) == ("38", "2")
    assert found["tha-now"] == "decided (Th1)"
    assert found["thb-now"] == "decided (Th2)"
    expected = {
        ("TH-a", "oscillation of period 120 s"): ("40", "0"),
        ("TH-a", "oscillation of period 240 s"): ("38", "2"),
        ("TH-a", "oscillation of period 7200 s"): ("40", "0"),
        ("TH-a", "air step"): ("40", "0"),
        ("TH-a", "hot start"): ("0", "40"),
        ("TH-b", "oscillation of period 120 s"): ("40", "0"),
        ("TH-b", "oscillation of period 240 s"): ("40", "0"),
        ("TH-b", "oscillation of period 7200 s"): ("40", "0"),
        ("TH-b", "air step"): ("40", "0"),
    }
    outcomes = {"TH-a": "decided (Th1): 40", "TH-b": "decided (Th2): 40"}
    table = rows(results, "thermal")
    seen = set()
    for row in table:
        key = next(k for k in expected if k[0] == row[0] and row[2].startswith(k[1]))
        seen.add(key)
        assert row[1] == outcomes[row[0]], row
        assert (row[3], row[4], row[5]) == (*expected[key], "0"), row
    assert len(table) == len(seen) == len(expected)


def test_the_page_draws_no_dataset_figure():
    """Both figures are simulated: they draw the networks' formulas and the
    counts of the controls file, no measurement."""
    assert dataset_figures(PAGE) == {}


def test_the_recorded_files_are_the_ones_the_product_names():
    # The experiment names the files with literal parts so that the lesson's
    # input digest follows them; they must stay the files the product names.
    from pbc.products.discovery_lab import recorded
    from pbc.products.discovery_lab import registration as reg

    assert md10.PART_2A / recorded.FILES[reg.SS] == md10.RECORDED_SS
    assert md10.PART_2A / recorded.FILES[reg.MS5] == md10.RECORDED_MS5
    assert set(recorded.FILES) == {reg.SS, reg.MS5}
    calibration = md10.PART_2A / recorded.CALIBRATION_FILES[reg.SS]
    assert calibration == md10.RECORDED_CALIBRATION
    for path in (md10.RECORDED_SS, md10.RECORDED_MS5, md10.RECORDED_CALIBRATION):
        assert path.is_file()
