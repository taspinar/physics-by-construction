"""The follow-up of F148 (Issue #647), step 5a: the calibration of another
method refused (the review of step 4, MIN1), the per-fit records of full
sessions (S1 of that review; F.7), and the orchestration of F.10
(``followup_runs``): the order, no part repeated and no file overwritten,
a failure recorded, the stops of F.10 (A) and (B), part 1's files checked,
the manifest, and the parts on small cases of the tests' own. Nothing here
is a registered computation: every case runs a tiny seed range and a subset
of the runs in a temporary directory, and the calibration and the
calibration subset are stood in for by part 1's values.
"""

import gzip
import json
import shutil
from pathlib import Path

import pytest

from pbc.products.discovery_lab import (
    calibrate,
    compare,
    controls,
    followup_runs,
    identify,
    rule,
    session,
)
from pbc.products.discovery_lab import registration as rg
from pbc.products.discovery_lab.__main__ import main as cli
from pbc.products.discovery_lab.family import member
from pbc.products.discovery_lab.followup_runs import Config, Refused, run_part

ROOT = Path(__file__).parents[2]
REGISTERED = ROOT / "products/discovery-lab/results/registered"


def registered(name: str):
    return json.loads((REGISTERED / name).read_text())


def run_of(key: str) -> rg.Run:
    return next(r for r in controls.all_runs() if r.key == key)


def quiet(*args):
    return None


# -- MIN1: the calibration of another method is refused ----------------------------


def test_a_calibration_of_another_method_is_refused(tmp_path, monkeypatch):
    ss_cal = registered("calibration.json")
    ms5_cal = ss_cal | {"method": rg.MS5}
    with pytest.raises(ValueError, match=r"by SS cannot set .* under MS5"):
        controls.run(tmp_path / "a.json", ss_cal, "d", keys=[], method=rg.MS5)
    with pytest.raises(ValueError, match=r"by MS5 cannot set .* under SS"):
        controls.run(tmp_path / "b.json", ms5_cal, "d", keys=[])
    with pytest.raises(ValueError, match=r"by SS cannot set .* under MS5"):
        compare.run(tmp_path / "c.json", ss_cal, "d", seeds=[], method=rg.MS5)
    with pytest.raises(ValueError, match=r"by MS5 cannot set .* under SS"):
        compare.run(tmp_path / "d.json", ms5_cal, "d", seeds=[])
    assert not list(tmp_path.iterdir())  # refused before anything is written
    # Accepted: SS with part 1's calibration, MS5 with its own and part 1's
    # data for the bands and the couplings (exempt, F.5).
    controls.run(tmp_path / "e.json", ss_cal, "d", keys=[], log=quiet)
    controls.run(
        tmp_path / "f.json", ms5_cal, "d", keys=[], log=quiet, method=rg.MS5,
        bands=ss_cal,
    )  # fmt: skip
    monkeypatch.setattr(compare, "couplings", lambda c: {})
    compare.run(
        tmp_path / "g.json", ms5_cal, "d", seeds=[], log=quiet, method=rg.MS5,
        fixed_couplings=registered("comparison.json")["couplings"],
    )  # fmt: skip


# -- S1: the per-fit records of full sessions --------------------------------------


def test_an_ss_session_keeps_part_1s_record_and_logs_only_on_request():
    run = run_of("C2a")
    th = calibrate.thresholds(run.scenario, registered("calibration.json"))
    plain = controls.session_of(run, 1, th, "digest")
    assert plain.fit_log == []
    # the record part 1 registered for this session (registration 14's fields)
    stored = next(
        s
        for e in registered("controls.json")["entries"]
        if e["key"] == "C2a"
        for s in e["sessions"]
        if s["seed"] == 1
    )
    summary = plain.summary()
    for key in ("outcome", "decided", "tie_group", "label", "readings"):
        assert summary[key] == stored[key], key
    logged = session.run_session(
        run.scenario, rg.Private(run.truth, 1), "S3", th, "digest", log_fits=True
    )
    assert logged.summary() == summary and logged.looks == plain.looks
    assert logged.ledger.record.configuration == plain.ledger.record.configuration
    sc = run.scenario
    assert len(logged.fit_log) == len(plain.looks) * len(sc.candidates)
    for row in logged.fit_log:
        look = plain.looks[row["look"] - 1]
        assert round(row["chi2"], 6) == look["fits"][row["member"]]["chi2"]
        readings = plain.readings_list[: row["readings"]]
        mem = member(row["member"])
        assert row["start"] == identify.start_index(mem, readings, sc.nodes, sc.port)
        assert row["method"] == rg.SS and row["seconds"] > 0


def test_an_ms5_session_logs_f7s_quantities_for_every_fit():
    run = run_of("C1")
    sc = run.scenario
    th = calibrate.thresholds(sc, registered("calibration.json"))
    result = controls.session_of(run, 1, th, "digest", rg.MS5)
    assert len(result.fit_log) == len(result.looks) * len(sc.candidates)
    for row in result.fit_log:
        readings = result.readings_list[: row["readings"]]
        found = identify.multi_start(member(row["member"]), readings, sc.nodes, sc.port)
        assert row["chi2"] == found.fit.chi2 == row["chi2_ms5"]
        assert row["chi2_ss"] == found.ss.chi2
        assert row["rank"] == found.winner + 1
        assert row["start"] == found.starts[found.winner]
        assert row["tie_decided"] == found.tie_decided and row["levels"] >= 1
        assert row["method"] == rg.MS5 and row["seconds"] > 0
    # the log changes nothing of the session
    again = controls.session_of(run, 1, th, "digest", rg.MS5)
    assert again.summary() == result.summary()
    assert "fit_log" not in result.summary()


# -- the orchestration: order, repeats, failures, F.10 (A) and (B) -------------------


def fake_parts(monkeypatch, behaviour, real=()):
    """Stand-in parts that write one small file each, or do what
    ``behaviour`` says (raise, return extra fields, or a function of the
    context that writes the part's files); the parts named in ``real``
    keep their own computation."""
    calls = []

    def make(name):
        def compute(ctx):
            calls.append(name)
            action = behaviour.get(name, {})
            if callable(action) and not isinstance(action, Exception):
                return action(ctx)
            if isinstance(action, Exception):
                (ctx.work / f"{name}.partial.json").write_text("{}\n")
                raise action
            (ctx.work / f"{name}.json").write_text(json.dumps({"part": name}) + "\n")
            return {"status": "completed"} | action

        return compute

    parts = tuple(
        followup_runs.Part(
            p.name,
            p.step,
            p.compute if p.name in real else make(p.name),
            p.needs_ms5_calibration,
            p.resumable,
            p.runner,
        )
        for p in followup_runs.PARTS
    )
    monkeypatch.setattr(followup_runs, "PARTS", parts)
    monkeypatch.setattr(followup_runs, "BY_NAME", {p.name: p for p in parts})
    return calls


NAMES = [p.name for p in followup_runs.PARTS]
TINY = Config(keys=("C2a",), exploratory=(1,), confirmatory=(41,))


def manifest_of(results: Path) -> dict:
    import yaml

    return yaml.safe_load((results / followup_runs.MANIFEST).read_text())


def test_the_parts_run_in_the_registered_order_once_each(tmp_path, monkeypatch):
    calls = fake_parts(monkeypatch, {"calibration": {"ms5_usable": True}})
    results = tmp_path / "results"
    with pytest.raises(Refused, match="needs the earlier parts first: calibration"):
        run_part("identity", results, TINY, quiet)
    for name in NAMES:
        run_part(name, results, TINY, quiet)
    assert calls == NAMES
    with pytest.raises(Refused, match="no part is repeated"):
        run_part("primary", results, TINY, quiet)
    manifest = manifest_of(results)
    assert manifest["registration"] == rg.FOLLOWUP_647_DIGEST
    assert manifest["part1_registration"] == rg.DIGEST
    assert [p["part"] for p in manifest["parts"]] == NAMES
    for entry in manifest["parts"]:
        assert entry["status"] == "completed"
        assert entry["part1_unchanged"] is True
        assert entry["part1_before"] == entry["part1_after"] == followup_runs.PART_1
        assert entry["code"] == session._code_identity()
        assert len(entry["commit"]) == 40
        assert (
            entry["platform"]["numpy"] and entry["configuration"]["registered"] is False
        )
    for name in NAMES:
        path = results / f"{name}.json"
        record = manifest["files"][f"{name}.json"]
        assert record["sha256"] == followup_runs.sha256(path) and record["part"] == name
    assert not (results / followup_runs.WORK).exists() or not any(
        (results / followup_runs.WORK).iterdir()
    )


def test_no_results_file_is_overwritten(tmp_path, monkeypatch):
    fake_parts(monkeypatch, {"calibration": {"ms5_usable": True}})
    results = tmp_path / "results"
    results.mkdir()
    (results / "calibration.json").write_text("kept\n")
    with pytest.raises(Refused, match=r"exist already: calibration\.json"):
        run_part("calibration", results, TINY, quiet)
    assert (results / "calibration.json").read_text() == "kept\n"
    assert not (results / followup_runs.MANIFEST).exists()


def test_a_failure_is_recorded_and_the_next_part_runs(tmp_path, monkeypatch):
    calls = fake_parts(
        monkeypatch,
        {"calibration": {"ms5_usable": True}, "same-data-exploratory": OSError("x")},
    )
    results = tmp_path / "results"
    for name in NAMES[:4]:
        run_part(name, results, TINY, quiet)
    parts = {p["part"]: p for p in manifest_of(results)["parts"]}
    failed = parts["same-data-exploratory"]
    assert failed["status"] == "failed" and "OSError: x" in failed["error"]
    assert failed["files"] == ["same-data-exploratory.partial.json"]  # kept, recorded
    assert parts["same-data-confirmatory"]["status"] == "completed"
    assert calls[-1] == "same-data-confirmatory"


def test_a_failed_identity_check_stops_every_later_part(tmp_path, monkeypatch):
    fake_parts(
        monkeypatch,
        {
            "calibration": {"ms5_usable": True},
            "identity": {"status": "failed", "identity_failed": True},
        },
    )
    results = tmp_path / "results"
    run_part("calibration", results, TINY, quiet)
    run_part("identity", results, TINY, quiet)
    for name in NAMES[2:]:
        with pytest.raises(Refused, match=r"F\.10 \(A\)"):
            run_part(name, results, TINY, quiet)
    with pytest.raises(Refused, match=r"F\.10 \(A\)"):
        run_part(
            "environment", results, TINY, quiet, out=tmp_path / "runner",
            runner="linux-arm64", attempt=1,
        )  # fmt: skip


def test_a_failed_ms5_calibration_stops_only_what_depends_on_it(tmp_path, monkeypatch):
    calls = fake_parts(
        monkeypatch, {"calibration": {"status": "failed", "ms5_usable": False}}
    )
    results = tmp_path / "results"
    for name in NAMES:
        run_part(name, results, TINY, quiet)
    parts = {p["part"]: p for p in manifest_of(results)["parts"]}
    dependent = {p.name for p in followup_runs.PARTS if p.needs_ms5_calibration}
    assert dependent == {
        "runs-ms5-exploratory",
        "runs-ms5-confirmatory",
        "primary",
        "secondary",
    }
    for name in NAMES:
        if name in dependent:
            assert parts[name]["status"] == "stopped", name
            assert parts[name]["reason"] == followup_runs.RULE_B
            assert name not in calls
        else:
            assert name in calls


def test_a_changed_file_of_part_1_or_another_configuration_is_refused(
    tmp_path, monkeypatch
):
    fake_parts(monkeypatch, {})
    root = tmp_path / "root"
    for path in [*followup_runs.PART_1, rg.FOLLOWUP_647_FILE]:
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, root / path)
    copy = Config(keys=("C2a",), root=root)
    run_part("calibration", tmp_path / "a", copy, quiet)
    target = root / "products/discovery-lab/results/registered/controls.json"
    target.write_bytes(target.read_bytes() + b" ")
    with pytest.raises(Refused, match="part 1 differs"):
        run_part("calibration", tmp_path / "b", copy, quiet)
    (root / rg.FOLLOWUP_647_FILE).write_text("edited\n")
    with pytest.raises(Refused, match="not the frozen registration"):
        run_part("calibration", tmp_path / "c", copy, quiet)
    # only the registered configuration writes the registered directory
    with pytest.raises(Refused, match="only the registered configuration"):
        run_part("calibration", ROOT / followup_runs.RESULTS, TINY, quiet)
    assert followup_runs.REGISTERED_CONFIG.registered and not TINY.registered


def test_a_runner_job_writes_only_its_directory(tmp_path, monkeypatch):
    fake_parts(monkeypatch, {"calibration": {"ms5_usable": True}})
    results = tmp_path / "results"
    job = {"runner": "linux-x86-64", "attempt": 1}
    with pytest.raises(Refused, match="needs the earlier parts first"):
        run_part("environment", results, TINY, quiet, out=tmp_path / "early", **job)
    for name in NAMES[: NAMES.index("environment")]:
        run_part(name, results, TINY, quiet)
    with pytest.raises(Refused, match="not a runner part"):
        run_part("primary", results, TINY, quiet, out=tmp_path / "x", **job)
    # MIN1 of review 01: a job names its runner and an attempt of at most six
    for wrong in ({}, {"runner": "linux-x86-64"}, job | {"attempt": 7}, job | {
        "runner": "linux-x86-64-avx512"}):  # fmt: skip
        with pytest.raises(Refused, match=r"its runner .* attempt, 1 to 6"):
            run_part("environment", results, TINY, quiet, out=tmp_path / "y", **wrong)
    busy = tmp_path / "busy"
    busy.mkdir()
    (busy / "file").write_text("")
    with pytest.raises(Refused, match="not empty"):
        run_part("environment", results, TINY, quiet, out=busy, **job)


def test_the_command_line_offers_no_other_seeds_and_refuses_out_of_order(capsys):
    with pytest.raises(SystemExit):
        cli(["followup", "primary", "--seeds", "1"])
    with pytest.raises(SystemExit):
        cli(["followup", "calibration-again"])
    args = ["followup", "primary", "--results", "/nonexistent/followup-647-test"]
    assert cli(args) == 2
    assert "needs the earlier parts first" in capsys.readouterr().err


# -- F.9 (ii) and (iii): the pieces --------------------------------------------------


def test_the_runner_groups():
    group = followup_runs.runner_group
    linux = "Linux-6.8-x86_64-with-glibc2.39"
    assert group({"platform": linux, "machine": "x86_64", "cpu_model":
                  "AMD EPYC 7763 64-Core Processor", "cpu_features": []}) == (
        "linux-x86-64-epyc-7763"
    )  # fmt: skip
    assert (
        group({"platform": linux, "machine": "x86_64", "cpu_features": ["AVX512F"]})
        == "linux-x86-64-avx512"
    )
    assert group({"platform": linux, "machine": "x86_64", "cpu_features": []}) is None
    assert group({"platform": "Linux-6.8-aarch64", "machine": "aarch64"}) == (
        "linux-arm64"
    )
    assert group({"platform": "macOS-15-arm64", "machine": "arm64"}) is None


def test_the_archived_list_is_read_as_the_script_prints_it():
    listing = "\n".join(
        [
            "sessions: ref 2, other 2, common 2",
            "  C3 k=0.00639297 S3 seed 4: decided/F4/9/True -> outside/None/9/False"
            " | adaptive choice: reading 7",
            "  (b) 1.5 T S3 seed 12: a -> b | optimisation: refinement: F4 at 8",
            "  C7a S3 seed 3: a -> b | adaptive choice: reading 8",
        ]
    )
    assert followup_runs.archived_sessions(listing) == [
        {"run": "C3 k=0.00639297", "strategy": "S3", "seed": 4, "k": 7},
        {"run": "C7a", "strategy": "S3", "seed": 3, "k": 8},
    ]
    s = rg.Setting(1, 1997.5050809645884, 1.0)
    assert followup_runs._archived_setting(repr(s)) == s


def record(settings, fits, looks=(), summary=None, **extra):
    return {
        "settings": settings,
        "fits": fits,
        "looks": list(looks),
        "summary": summary or {"frozen": []},
    } | extra


def fit_row(readings, start=3, chi2=10.0, u=(1.0, 2.0), name="F2"):
    return {"member": name, "readings": readings, "start": start, "chi2": chi2, "u": u}


def test_the_class_of_the_first_divergence():
    first = followup_runs.first_divergence
    s = [[0, 1.0], [0, 2.0], [0, 3.0], [0, 4.0], [0, 5.0]]
    base = record(s, [fit_row(4), fit_row(5)])
    assert first(base, base) == ("none found", "")
    moved = record([*s[:4], [0, 6.0]], [fit_row(4), fit_row(5)])
    assert first(base, moved) == ("adaptive choice", "reading 5")
    assert (
        first(base, record(s, [fit_row(4, start=9), fit_row(5)]))[0] == "start choice"
    )
    assert first(base, record(s, [fit_row(4, chi2=10.0001), fit_row(5)]))[0] == (
        "refinement"
    )
    assert first(base, record(s, [fit_row(4, chi2=10.0 + 1e-6), fit_row(5)]))[0] == (
        "none found"
    )  # within the 1e-6 relative gap of the archive's script
    look = {
        "readings": 4, "fits": {"F2": {"accepted": True, "in_contention": True}},
        "rejected": {}, "remaining": ["F2"], "top": "F2", "rival": None,
        "outcome": None, "decided": None,
    }  # fmt: skip
    a = record(s, [fit_row(4), fit_row(5)], [look])
    b = record(s, [fit_row(4), fit_row(5)], [look | {"outcome": "decided"}])
    assert first(a, b)[0] == "threshold"
    assert first(base, record(s, [fit_row(4)]))[0] == "structure"
    c = record(s, [fit_row(4), fit_row(5)], withheld_category="passed")
    d = record(s, [fit_row(4), fit_row(5)], withheld_category="failed")
    assert first(c, d)[0] == "withheld evaluation"


# -- the parts on small cases ----------------------------------------------------------


def stand_ins(monkeypatch):
    """Part 1's calibration entries for the MS5 calibration (a calibration of
    1,000 data sets per null point is no test), part 1's couplings for the
    comparison's own bisection, and a short calibration subset."""
    part1 = {e["key"]: e for e in registered("calibration.json")["calibrations"]}
    monkeypatch.setattr(
        calibrate, "compute", lambda c, points, method=rg.SS: dict(part1[c.key])
    )
    fixed = {float(m): v for m, v in registered("comparison.json")["couplings"].items()}
    monkeypatch.setattr(compare, "couplings", lambda calibration: fixed)
    monkeypatch.setattr(calibrate, "ci_subset", lambda data: ([1.0, 2.0], [1.0, 2.0]))


def fake_archive(directory: Path, run: rg.Run, seed: int, k: int) -> None:
    """A stand-in for the archive: a script that lists one session as an
    adaptive-choice divergence at reading k, and both diagnostic files
    holding that session's readings as the archive wrote them."""
    th = calibrate.thresholds(run.scenario, registered("calibration.json"))
    result = controls.session_of(run, seed, th, "digest")
    row = {
        "kind": "control",
        "key": run.key,
        "strategy": "S3",
        "seed": seed,
        "settings": [repr(r.setting) for r in result.readings_list],
        "values": [list(r.values) for r in result.readings_list],
        "ses": [list(r.ses) for r in result.readings_list],
    }
    for name in followup_runs.ARCHIVED_READINGS.values():
        (directory / name).parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(directory / name, "wt") as handle:
            handle.write(json.dumps(row) + "\n")
    (directory / "compare_diag.py").write_text(
        f"print('  {run.key} S3 seed {seed}: a -> b | adaptive choice: reading {k}')\n"
    )


def test_every_part_on_a_small_case(tmp_path, monkeypatch):
    stand_ins(monkeypatch)
    monkeypatch.setattr(followup_runs, "check_archive", lambda archive: None)
    monkeypatch.setattr(followup_runs, "ARCHIVED_SESSIONS", 1)  # the stand-in's
    archive = tmp_path / "archive"
    fake_archive(archive, run_of("C7a"), 1, 7)
    c3 = next(r for r in controls.all_runs() if r.key == followup_runs.C3_SECONDARY)
    config = Config(
        keys=("C2a", "(a)"),
        exploratory=(1,),
        confirmatory=(41,),
        calibration_runs=(run_of("C2a"), c3),
        ci_seeds=(1,),
    )
    results = tmp_path / "results"
    runners = tmp_path / "runners"

    def part(name, **kw):
        return run_part(name, results, config, quiet, archive=archive, **kw)

    assert part("calibration")["ms5_usable"] is True
    ms5 = json.loads((results / "calibration-ms5.json").read_text())
    assert ms5["method"] == rg.MS5 and ms5["followup"] == rg.FOLLOWUP_647_DIGEST
    # it uses none; its own digest is the manifest's
    assert ms5["calibration_digests"] == {}
    part1_cal = {followup_runs.PART1_CALIBRATION: calibrate.digest(
        REGISTERED / "calibration.json")}  # fmt: skip
    both = part1_cal | {
        "calibration-ms5.json": calibrate.digest(results / "calibration-ms5.json")
    }
    assert calibrate.method_of(ms5) == rg.MS5

    entry = part("identity")
    assert entry["status"] == "completed" and not entry.get("identity_failed")
    identity = json.loads((results / "identity.json").read_text())
    assert identity["identical"] and identity["sessions_compared"] == 1 + 3
    assert identity["calibration_digests"] == part1_cal
    assert identity["fields"] == [
        "outcome",
        "decided",
        "tie_group",
        "label",
        "readings",
    ]

    part("same-data-exploratory")
    found = json.loads((results / "same-data-exploratory.json").read_text())
    (session_found,) = found["sessions"]
    assert session_found["run"] == "C2a" and session_found["seed"] == 1
    assert set(session_found["outcomes"]) == {
        "SS, part 1's calibration",
        "MS5, part 1's calibration",
        "MS5, MS5's calibration",
    }
    path = results / "same-data-exploratory-fits.jsonl.gz"
    rows = followup_runs.read_jsonl_gz(path)
    assert rows and all(r["ss_equal"] for r in rows)
    # M2 of review 01: every file records F.10's fields, the gzip ones in a
    # first header line
    assert followup_runs.read_jsonl_header(path) == {
        k: v for k, v in found.items() if k in followup_runs.read_jsonl_header(path)
    }
    assert_record(followup_runs.read_jsonl_header(path), both)
    assert_record(found, both)
    assert {r["member"] for r in rows} == {"F1", "F2"}
    part("same-data-confirmatory")

    part("runs-ss-confirmatory")
    data = json.loads((results / "controls-ss-confirmatory.json").read_text())
    assert [e["key"] for e in data["entries"]] == ["C2a"]
    assert data["entries"][0]["seeds"] == [41]
    assert (
        data["followup"] == rg.FOLLOWUP_647_DIGEST and data["label"] == "confirmatory"
    )
    assert data["calibration"] == calibrate.digest(REGISTERED / "calibration.json")
    assert_record(data, part1_cal)
    assert "withheld_category" in data["entries"][0]["sessions"][0]  # 9a
    assert not (results / "fits-ss-confirmatory.jsonl.gz").exists()

    part("runs-ms5-exploratory")
    data = json.loads((results / "controls-ms5-exploratory.json").read_text())
    assert data["method"] == rg.MS5
    assert data["calibration"] == calibrate.digest(results / "calibration-ms5.json")
    fits = followup_runs.read_jsonl_gz(results / "fits-ms5-exploratory.jsonl.gz")
    assert_record(data, both)
    assert followup_runs.read_jsonl_header(
        results / "fits-ms5-exploratory.jsonl.gz"
    ) == {k: data[k] for k in followup_runs.read_jsonl_header(
        results / "fits-ms5-exploratory.jsonl.gz")}  # fmt: skip
    assert {(f["run"], f["strategy"]) for f in fits} == {
        ("C2a", "S3"),
        ("(a)", "S1"),
        ("(a)", "S2"),
        ("(a)", "S3"),
    }
    part("runs-ms5-confirmatory")

    part("primary")
    primary = json.loads((results / "primary.json").read_text())
    for label, seed in (("confirmatory", 41), ("exploratory", 1)):
        assert primary[label]["seeds"] == [seed] and primary[label]["p"] == 1.0
    assert_record(primary, both)
    part("secondary")
    secondary = json.loads((results / "secondary.json").read_text())
    assert_record(secondary, both)
    assert set(secondary["multiples_of_ms5_T_at_part_1s_couplings"]) == {
        "0.5",
        "1.5",
        "4.0",
    }

    part("environment")
    recording = followup_runs.read_jsonl_gz(results / "recording-environment.jsonl.gz")
    assert_record(
        followup_runs.read_jsonl_header(results / "recording-environment.jsonl.gz"),
        both,
    )
    assert_record(
        json.loads((results / "recording-platform.json").read_text())["header"], both
    )
    kinds = {(r["kind"], r["method"]) for r in recording}
    assert kinds == {
        (k, m) for k in ("ci", "calibration subset") for m in ("SS", "MS5")
    }
    part("divergence")
    divergence = json.loads((results / "divergence-mac.json").read_text())
    (one,) = divergence["sessions"]
    assert one["reproduced"] is True and set(one["registered"]) == set(
        one["five_start"]
    )
    assert_record(divergence, part1_cal)
    parts = {p["part"]: p for p in manifest_of(results)["parts"]}
    assert parts["divergence"]["status"] == "completed"
    assert parts["primary"]["calibration_digests"] == both
    assert parts["identity"]["calibration_digests"] == part1_cal

    # two runner jobs: one of the arm64 group, one of the x86-64 AVX-512 group
    for job, group, readings in (
        ("1-arm", "linux-arm64", None),
        ("2-x86", None, "x86"),
    ):
        out = runners / job
        if readings is None:
            out.mkdir(parents=True)
            for name in ("environment.jsonl.gz", "platform.json"):
                shutil.copyfile(results / f"recording-{name}", out / name)
            facts = json.loads((out / "platform.json").read_text())
            job_ = {"runner": "linux-arm64", "attempt": 1}
            (out / "platform.json").write_text(
                json.dumps(facts | {"group": group, "job": job_})
            )
        else:
            run_part(
                "divergence", results, config, quiet, out=out, archive=archive,
                readings=readings, runner="linux-x86-64", attempt=1,
            )  # fmt: skip
            assert sorted(p.name for p in out.iterdir()) == [
                "divergence-x86.json",
                "platform.json",
            ]
            path = out / "divergence-x86.json"
            data = json.loads(path.read_text())
            path.write_text(json.dumps(data | {"group": "linux-x86-64-avx512"}))
    part("environments", runners=runners)
    environments = json.loads((results / "environments.json").read_text())
    assert_record(environments, both)
    arm = environments["groups"]["linux-arm64"]
    assert arm["examined"] and arm["SS"]["ci_subset_identical"]
    assert arm["job"] == "1-arm" and arm["attempt"] == 1
    assert arm["MS5"]["identical_strict"] == arm["MS5"]["sessions"] > 0
    assert not environments["groups"]["linux-x86-64-epyc-7763"]["examined"]
    part("divergences", runners=runners)
    divergences = json.loads((results / "divergences.json").read_text())
    assert_record(divergences, part1_cal)
    (row,) = divergences["sessions"]
    assert row["class"] in ("b", "c") and row["same_design"]["registered"]

    manifest = manifest_of(results)
    assert [p["part"] for p in manifest["parts"]] == NAMES
    assert all(p["part1_unchanged"] for p in manifest["parts"])
    for name, record_ in manifest["files"].items():
        assert followup_runs.sha256(results / name) == record_["sha256"], name


def assert_record(record, calibrations):
    """F.10's per-file record: the registration's digest, the code
    identity, the calibrations' digests, the platform, and the seeds."""
    assert record["followup"] == rg.FOLLOWUP_647_DIGEST
    assert record["code"] == session._code_identity()
    assert record["calibration_digests"] == calibrations
    assert record["platform"]["numpy"]
    assert record["configuration"]["exploratory"]


def test_the_same_data_replay_with_part_1s_threshold_is_the_session():
    """F.7's S1 outcome under SS from the refits equals the S1 session (the
    replay the orchestration calls; step 4 tests it under both methods)."""
    run = run_of("C2a")
    sc = run.scenario
    th = calibrate.thresholds(sc, registered("calibration.json"))
    measurements = followup_runs.followup.s1_measurements(sc, rg.Private(run.truth, 2))
    fits = {
        n: {c: identify.fit(member(c), r, sc.nodes, sc.port) for c in sc.candidates}
        for n, r in followup_runs.followup.looks(measurements)
    }
    found = followup_runs._replayed(sc, measurements, fits, th)
    direct = session.run_session(sc, rg.Private(run.truth, 2), "S1", th)
    assert found["outcome"] == direct.outcome and found["readings"] == direct.readings
    assert found["outcome"] in rule.OUTCOMES


# -- M1 of review 01: primary and secondary only on complete, completed sources ----


SMALL = Config(
    keys=("C3 k=0.001", "(b) 0.5 T"), exploratory=(1,), confirmatory=(41, 42)
)


def ms5_calibration_stand_in(ctx):
    data = registered("calibration.json") | {"method": rg.MS5}
    followup_runs.write_json(ctx.work / followup_runs.MS5_CALIBRATION, data)
    return {"status": "completed", "ms5_usable": True}


def runs_stand_in(tag, seeds, drop=(), fail=False):
    """The files of a runs part with every session outside the family:
    C3 k=0.001 and (b) 0.5 T under S1 to S3; ``drop`` leaves out runs
    ("<key>" or "<key> <strategy>") or (run, seed) pairs; ``fail`` raises
    after writing, as a part that fails mid-way."""

    def sessions(name):
        return [
            {"seed": s, "outcome": rule.OUTSIDE} for s in seeds if (name, s) not in drop
        ]

    def compute(ctx):
        entries = [{"key": "C3 k=0.001", "sessions": sessions("C3 k=0.001")}]
        compared = [
            {
                "key": "(b) 0.5 T",
                "strategy": st,
                "sessions": sessions(f"(b) 0.5 T {st}"),
            }
            for st in rg.STRATEGIES
            if f"(b) 0.5 T {st}" not in drop
        ]
        followup_runs.write_json(
            ctx.work / f"controls-{tag}.json", {"entries": entries}
        )
        comparison = {"entries": compared}
        if not fail:
            comparison["hypothesis"] = {"supported": False}
        followup_runs.write_json(ctx.work / f"comparison-{tag}.json", comparison)
        if fail:
            raise RuntimeError("stopped mid-way")
        return {"status": "completed"}

    return compute


def test_primary_and_secondary_refuse_a_failed_or_incomplete_source(
    tmp_path, monkeypatch
):
    behaviour = {
        "calibration": ms5_calibration_stand_in,
        "runs-ss-confirmatory": runs_stand_in(
            "ss-confirmatory", (41, 42), drop={"(b) 0.5 T S3"}, fail=True
        ),
        "runs-ms5-exploratory": runs_stand_in("ms5-exploratory", (1,)),
        "runs-ms5-confirmatory": runs_stand_in(
            "ms5-confirmatory", (41, 42), drop={("C3 k=0.001", 42)}
        ),
    }
    fake_parts(monkeypatch, behaviour, real=("primary", "secondary"))
    results = tmp_path / "results"
    for name in NAMES[: NAMES.index("secondary") + 1]:
        run_part(name, results, SMALL, quiet)
    parts = {p["part"]: p for p in manifest_of(results)["parts"]}
    assert parts["runs-ss-confirmatory"]["status"] == "failed"
    for name in ("primary", "secondary"):
        entry = parts[name]
        assert entry["status"] == "failed", name
        assert "runs-ss-confirmatory is recorded failed" in entry["reason"], name
        assert "C3 k=0.001 seed 42" in entry["reason"], name
    primary = json.loads((results / "primary.json").read_text())
    assert "p" not in primary["confirmatory"]  # the test is not computed
    assert primary["confirmatory"]["not_computed"]
    assert primary["exploratory"]["p"] == 1.0  # its sources are complete
    secondary = json.loads((results / "secondary.json").read_text())
    assert secondary["SS confirmatory"]["not_computed"]
    assert secondary["MS5 confirmatory"]["not_computed"]
    assert "not_computed" not in secondary["MS5 exploratory"]


def test_the_primary_reads_exactly_the_21_f4_truth_runs():
    expected = followup_runs.f4_truth_runs(REGISTERED_CONTEXT_KS, lambda key: True)
    assert len(expected) == 21
    assert sum(1 for r in expected if r.startswith("C3")) == 12


REGISTERED_CONTEXT_KS = {
    float(m): v["k"] for m, v in registered("comparison.json")["couplings"].items()
}


# -- MIN1 of review 01: six attempts per runner (F.9 ii) -----------------------------


def runner_jobs(directory: Path, jobs, rows) -> None:
    """Runner directories: (name, job record, the group it landed in)."""
    for name, job, group in jobs:
        out = directory / name
        out.mkdir(parents=True)
        followup_runs.write_jsonl_gz(out / "environment.jsonl.gz", rows, {})
        (out / "platform.json").write_text(json.dumps({"group": group, "job": job}))


def test_a_group_reached_after_the_sixth_attempt_is_not_examined(tmp_path):
    avx, epyc = "linux-x86-64-avx512", "linux-x86-64-epyc-7763"
    rows = [{"kind": "calibration subset", "method": "SS", "recomputed": [1.0]}]
    results, work = tmp_path / "results", tmp_path / "work"
    work.mkdir()
    followup_runs.write_jsonl_gz(results / "recording-environment.jsonl.gz", rows, {})
    x86 = [
        (f"{i}-x86", {"runner": "linux-x86-64", "attempt": i}, epyc if i == 7 else avx)
        for i in range(1, 8)
    ]
    runner_jobs(
        tmp_path / "runners",
        [*x86, ("arm-unnamed", None, "linux-arm64")],
        rows,
    )
    ctx = followup_runs.Context(
        TINY, results, work, quiet, runners=tmp_path / "runners", ms5_usable=False,
        done={"environment": {"status": "completed"}},
    )  # fmt: skip
    assert followup_runs.compute_environments(ctx)["status"] == "completed"
    report = json.loads((work / "environments.json").read_text())
    groups = report["groups"]
    assert groups[avx]["examined"] and groups[avx]["job"] == "1-x86"
    assert not groups[epyc]["examined"]  # reached on the seventh attempt only
    assert [a["attempt"] for a in groups[epyc]["attempts"]] == [1, 2, 3, 4, 5, 6]
    assert not groups["linux-arm64"]["examined"]  # its one job names no attempt
    rejected = {r["job"]: r["reason"] for r in report["rejected_jobs"]}
    assert rejected == {
        "7-x86": "beyond the sixth",
        "arm-unnamed": "no runner and attempt recorded",
    }
    # a repeated attempt number hides no attempt: the second "1" is the second
    twice = [("a", {"runner": "linux-x86-64", "attempt": 1}, avx)] * 6 + [
        ("b", {"runner": "linux-x86-64", "attempt": 1}, epyc)
    ]
    found = followup_runs.reach(twice)
    assert epyc not in found["reached"] and found["rejected"][0]["attempt"] == 7


def test_the_platform_comparisons_need_their_recording_part_completed(tmp_path):
    for part, compute in (
        ("environment", followup_runs.compute_environments),
        ("divergence", followup_runs.compute_divergences),
    ):
        work = tmp_path / part
        work.mkdir()
        ctx = followup_runs.Context(
            TINY, tmp_path / "results", work, quiet, ms5_usable=False,
            done={part: {"status": "failed", "error": "OSError: x"}},
        )  # fmt: skip
        found = compute(ctx)
        assert found["status"] == "failed"
        assert f"{part} is recorded failed (OSError: x)" in found["reason"]
        (written,) = work.iterdir()
        assert json.loads(written.read_text())["not_computed"]
