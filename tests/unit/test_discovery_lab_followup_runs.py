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

import copy
import gzip
import hashlib
import json
import shutil
import warnings
from pathlib import Path

import pytest
from support import lesson_checks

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


class SmallCaseDeviationWarning(UserWarning):
    """A small-case session computed on this machine differs from part 1's
    registered file (the platform dependence of addendum 14): reported, not
    enforced, since the identity part is tested against this machine's own
    reference sessions."""


def registered(name: str):
    return json.loads((REGISTERED / name).read_text())


def run_of(key: str) -> rg.Run:
    return next(r for r in controls.all_runs() if r.key == key)


def quiet(*args):
    return None


def result(results: Path, name: str):
    """A results file by the name its writer gives it, read where the
    orchestration put it (``<name>.gz`` for a compressed kind)."""
    return followup_runs.read_json(followup_runs.located(results, name))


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


# Issue 702 (the owner's decision of 2026-12-09, option A): F.9 (i)
# registers the identity with part 1's files on the recording platform
# (macOS arm64) only, and sessions with F4 differ between Linux processors
# (the addendum to registration 14). The small case therefore compares the
# identity part's sessions with reference sessions computed on the running
# machine, the five fields exactly. The reference is computed here, one
# session at a time with the session engine and part 1's thresholds and
# couplings, without ``followup_runs`` (not its parts, its ``run_sessions``,
# nor the writers ``controls.run`` and ``compare.run`` it calls), so that
# the orchestration under test is not its own reference.
IDENTITY_FIELDS = ("outcome", "decided", "tie_group", "label", "readings")


def as_stored(summary: dict) -> dict:
    """A session's five fields as a results file stores them (JSON)."""
    found = json.loads(json.dumps(summary, default=controls._plain))
    return {name: found[name] for name in IDENTITY_FIELDS}


def reference_sessions(config: Config) -> dict:
    """The five fields of every session the identity part computes under
    ``config`` (SS, the exploratory seeds, the withheld route of 9a),
    computed on this machine, by (kind, run, strategy, seed); the
    strategy of a control is "", as its entry has none."""
    calibration = registered("calibration.json")
    digest = calibrate.digest(REGISTERED / "calibration.json")
    found = {}
    for run in controls.all_runs():
        if not config.wanted(run.key) or run.key == "C5":
            continue
        th = calibrate.thresholds(run.scenario, calibration)
        for seed in config.exploratory:
            result = controls.session_of(run, seed, th, digest, evaluability=True)
            found[("controls", run.key, "", seed)] = as_stored(result.summary())
    couplings = registered("comparison.json")["couplings"]
    ks = {float(m): v["k"] for m, v in couplings.items()}
    for run in rg.comparison_runs(ks):
        if not config.wanted(run.key):
            continue
        th = calibrate.thresholds(run.scenario, calibration)
        for strategy in rg.STRATEGIES:
            for seed in config.exploratory:
                result = session.run_session(
                    run.scenario, rg.Private(run.truth, seed), strategy, th,
                    digest, evaluability=True,
                )  # fmt: skip
                key = ("comparison", run.key, strategy, seed)
                found[key] = as_stored(result.summary())
    return found


def with_reference(reference: dict) -> tuple[dict, list]:
    """Part 1's controls and comparison files as registered, except that
    the five fields of every session in ``reference`` are the reference's;
    and the sessions whose registered fields differ from the reference
    (reported, never asserted: a property of the platform)."""
    files, differing = {}, []
    for kind, name in (("controls", controls.FILE), ("comparison", compare.FILE)):
        data = copy.deepcopy(registered(name))
        for entry in data["entries"]:
            for stored in entry.get("sessions", []):
                key = (kind, entry["key"], entry.get("strategy", ""), stored["seed"])
                if key in reference:
                    if any(stored[f] != reference[key][f] for f in IDENTITY_FIELDS):
                        differing.append(key)
                    stored.update(reference[key])
        files[name] = data
    return files, differing


def part1_as(monkeypatch, files: dict) -> None:
    """``Context.part1`` reads ``files`` instead of part 1's files of the
    same name (the identity part's comparison only)."""
    original = followup_runs.Context.part1

    def part1(self, name):
        if name in files:
            return copy.deepcopy(files[name])
        return original(self, name)

    monkeypatch.setattr(followup_runs.Context, "part1", part1)


def every_part_on_a_small_case(tmp_path, monkeypatch):
    stand_ins(monkeypatch)
    monkeypatch.setattr(followup_runs, "check_archive", lambda archive: None)
    monkeypatch.setattr(followup_runs, "ARCHIVED_SESSIONS", 1)  # the stand-in's
    archive = tmp_path / "archive"
    fake_archive(archive, run_of("C7a"), 1, 7)
    c3 = next(r for r in controls.all_runs() if r.key == followup_runs.C3_SECONDARY)
    # S1 of review round 2 of step 5a: F4-truth runs (C3 at k = 0.0064 and
    # (b) 1.5 T under S1 to S3), so that the primary and the secondary are
    # computed from files the orchestration wrote.
    config = Config(
        keys=("C2a", followup_runs.C3_SECONDARY, followup_runs.B_HYPOTHESIS),
        exploratory=(1,),
        confirmatory=(41,),
        calibration_runs=(run_of("C2a"), c3),
        ci_seeds=(1,),
    )
    results = tmp_path / "results"
    archived = results / followup_runs.ARCHIVE_DIRECTORY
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

    reference = reference_sessions(config)
    assert len(reference) == 1 + 1 + 3
    files, differing = with_reference(reference)
    if differing:  # shown in pytest's warnings summary, so also in a passing log
        warnings.warn(
            f"small-case sessions of this machine unlike part 1's files: {differing}",
            SmallCaseDeviationWarning,
            stacklevel=1,
        )
    with monkeypatch.context() as patched:  # the identity part only
        part1_as(patched, files)
        entry = part("identity")
    assert entry["status"] == "completed" and not entry.get("identity_failed")
    identity = json.loads((results / "identity.json").read_text())
    assert identity["identical"] and identity["sessions_compared"] == 1 + 1 + 3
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
    assert [(x["run"], x["seed"]) for x in found["sessions"]] == [
        ("C2a", 1),
        (followup_runs.C3_SECONDARY, 1),
        ("(b) 1.5 T", 1),
    ]
    session_found = found["sessions"][0]
    assert set(session_found["outcomes"]) == {
        "SS, part 1's calibration",
        "MS5, part 1's calibration",
        "MS5, MS5's calibration",
    }
    # the per-fit rows go to the archive directory, never beside the manifest
    assert not (results / "same-data-exploratory-fits.jsonl.gz").exists()
    path = archived / "same-data-exploratory-fits.jsonl.gz"
    rows = followup_runs.read_jsonl_gz(path)
    assert rows and all(r["ss_equal"] for r in rows)
    # M2 of review 01: every file records F.10's fields, the gzip ones in a
    # first header line
    assert followup_runs.read_jsonl_header(path) == {
        k: v for k, v in found.items() if k in followup_runs.read_jsonl_header(path)
    }
    assert_record(followup_runs.read_jsonl_header(path), both)
    assert_record(found, both)
    assert {r["member"] for r in rows if r["run"] == "C2a"} == {"F1", "F2"}
    assert "F4" in {r["member"] for r in rows if r["run"] == "(b) 1.5 T"}
    part("same-data-confirmatory")

    part("runs-ss-confirmatory")
    data = result(results, "controls-ss-confirmatory.json")
    assert [e["key"] for e in data["entries"]] == ["C2a", followup_runs.C3_SECONDARY]
    assert data["entries"][0]["seeds"] == [41]
    assert (
        data["followup"] == rg.FOLLOWUP_647_DIGEST and data["label"] == "confirmatory"
    )
    assert data["calibration"] == calibrate.digest(REGISTERED / "calibration.json")
    assert_record(data, part1_cal)
    assert "withheld_category" in data["entries"][0]["sessions"][0]  # 9a
    assert not (results / "fits-ss-confirmatory.jsonl.gz").exists()
    assert not (archived / "fits-ss-confirmatory.jsonl.gz").exists()

    part("runs-ms5-exploratory")
    data = result(results, "controls-ms5-exploratory.json")
    assert data["method"] == rg.MS5
    assert data["calibration"] == calibrate.digest(results / "calibration-ms5.json")
    fits = followup_runs.read_jsonl_gz(archived / "fits-ms5-exploratory.jsonl.gz")
    assert_record(data, both)
    assert followup_runs.read_jsonl_header(
        archived / "fits-ms5-exploratory.jsonl.gz"
    ) == {k: data[k] for k in followup_runs.read_jsonl_header(
        archived / "fits-ms5-exploratory.jsonl.gz")}  # fmt: skip
    assert {(f["run"], f["strategy"]) for f in fits} == {
        ("C2a", "S3"),
        (followup_runs.C3_SECONDARY, "S3"),
        ("(b) 1.5 T", "S1"),
        ("(b) 1.5 T", "S2"),
        ("(b) 1.5 T", "S3"),
    }
    part("runs-ms5-confirmatory")

    entry = part("primary")
    assert entry["status"] == "completed", entry.get("reason")
    primary = json.loads((results / "primary.json").read_text())
    f4_runs = [followup_runs.C3_SECONDARY] + [f"(b) 1.5 T {s}" for s in rg.STRATEGIES]
    for label, seed in (("confirmatory", 41), ("exploratory", 1)):
        found = primary[label]
        assert "not_computed" not in found and found["seeds"] == [seed]
        assert sorted(found["per_run"]) == sorted(f4_runs)
        # X_s and Y_s are the counts of the files the runs parts wrote (part
        # 1's files for X_s on the exploratory seed)
        ss_tag = None if label == "exploratory" else "ss-confirmatory"
        for method, tag in (("SS", ss_tag), ("MS5", f"ms5-{label}")):
            if tag is None:
                files = (registered("controls.json"), registered("comparison.json"))
            else:
                files = tuple(
                    result(results, f"{kind}-{tag}.json")
                    for kind in ("controls", "comparison")
                )
            x, per_run = followup_runs.outside_counts(*files, [seed], config.wanted)
            assert found["per_seed"][str(seed)][method] == x[seed], (label, method)
            assert {r: v[method] for r, v in found["per_run"].items()} == per_run
        assert found["n_plus"] + found["n_minus"] + found["n_0"] == 1
        assert 0.0 <= found["p"] <= 1.0
    assert_record(primary, both)
    entry = part("secondary")
    assert entry["status"] == "completed", entry.get("reason")
    secondary = json.loads((results / "secondary.json").read_text())
    assert_record(secondary, both)
    for name in ("SS confirmatory", "MS5 confirmatory", "MS5 exploratory"):
        found = secondary[name]
        assert "not_computed" not in found, name
        assert found["C3 at k = 0.0064"]["counts"] is not None, name
        assert "passed" in found["C3 at k = 0.0064"], name
        assert found["hypothesis"] is not None, name
        assert [c["key"] for c in found["controls"]] == ["C2a"], name
    # Issue #672: the manifest's summary holds the values of secondary.json
    recorded_ = {p["part"]: p for p in manifest_of(results)["parts"]}["secondary"]
    assert set(recorded_["summary"]) == {
        "SS confirmatory",
        "MS5 confirmatory",
        "MS5 exploratory",
    }
    for name, shown in recorded_["summary"].items():
        found = secondary[name]
        c3_found, c2a = found["C3 at k = 0.0064"], found["controls"][0]
        assert shown["C3 at k = 0.0064"] == {
            "counts": c3_found["counts"],
            "passed": c3_found["passed"],
        }, name
        assert shown["hypothesis"] == {
            "p": found["hypothesis"]["p"],
            "supported": found["hypothesis"]["supported"],
        }, name
        assert shown["controls"] == {
            "passed": int(c2a["passed"] is True),
            "failed": int(c2a["passed"] is False),
            "no_criterion": int(c2a["passed"] is None),
        }, name
    assert set(secondary["multiples_of_ms5_T_at_part_1s_couplings"]) == {
        "0.5",
        "1.5",
        "4.0",
    }

    part("environment")
    recording = followup_runs.read_jsonl_gz(archived / "recording-environment.jsonl.gz")
    assert_record(
        followup_runs.read_jsonl_header(archived / "recording-environment.jsonl.gz"),
        both,
    )
    assert_record(
        json.loads((results / "recording-platform.json").read_text())["header"], both
    )
    kinds = {(r["kind"], r["method"]) for r in recording}
    assert kinds == {
        (k, m) for k in ("ci", "calibration subset", "f4") for m in ("SS", "MS5")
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
                shutil.copyfile(
                    followup_runs.located(results, f"recording-{name}"), out / name
                )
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
    assert all(p["limits"]["within"] for p in manifest["parts"])
    for name, record_ in manifest["files"].items():
        path = followup_runs.located(results, name)
        assert followup_runs.sha256(path) == record_["sha256"], name
        assert path.stat().st_size == record_["bytes"], name
    # the archive: every row file and only those, each named with its part
    # and "archived" empty until the DOI is recorded
    gz = {n for n in manifest["files"] if n.endswith(".jsonl.gz")}
    assert gz == {
        "same-data-exploratory-fits.jsonl.gz",
        "same-data-confirmatory-fits.jsonl.gz",
        "fits-ms5-exploratory.jsonl.gz",
        "fits-ms5-confirmatory.jsonl.gz",
        "recording-environment.jsonl.gz",
        "linux-arm64-environment.jsonl.gz",
    }
    for name, record_ in manifest["files"].items():
        assert ("archived" in record_) == (name in gz), name
        assert record_.get("archived") is None
    assert sorted(p.name for p in archived.iterdir()) == sorted(gz)
    assert not list(results.glob("*.jsonl.gz"))
    # the owner's decision of 2026-12-04: the session files of the identity
    # part and of the three runs parts are committed compressed, each entry
    # with the committed file's SHA-256 and size and its content's, the
    # compressed file exactly the deterministic gzip of the content
    compressed = {
        f"{kind}-{tag}.json.gz"
        for kind in ("controls", "comparison")
        for tag in (
            "identity-ss",
            "ss-confirmatory",
            "ms5-exploratory",
            "ms5-confirmatory",
        )
    }
    assert {n for n, e in manifest["files"].items() if "content_sha256" in e} == (
        compressed
    )
    assert {p.name for p in results.glob("*.gz")} == compressed
    assert not [
        p.name for p in results.iterdir() if followup_runs.compressed_kind(p.name)
    ]
    for name in compressed:
        record_ = manifest["files"][name]
        packed = (results / name).read_bytes()
        content = gzip.decompress(packed)
        assert followup_runs.compress(content) == packed, name
        assert len(content) == record_["content_bytes"], name
        assert hashlib.sha256(content).hexdigest() == (record_["content_sha256"])
        assert set(record_) == {
            "sha256", "bytes", "part", "content_sha256", "content_bytes"
        }  # fmt: skip
    parts = {p["part"]: p for p in manifest["parts"]}
    assert set(parts["identity"]["files"]) >= {
        "controls-identity-ss.json.gz",
        "comparison-identity-ss.json.gz",
    }
    assert manifest["compressed"] == followup_runs.COMPRESSED_STATEMENT
    return results, manifest


def test_a_difference_from_the_reference_fails_the_identity_and_stops_the_rest(
    tmp_path, monkeypatch
):
    """Issue 702, condition 3: the real identity part, against a reference
    with one field forced to differ, ends failed with that difference, and
    F.10 (A) stops every later part."""
    stand_ins(monkeypatch)
    config = Config(
        keys=("C2a",),
        exploratory=(1,),
        confirmatory=(41,),
        calibration_runs=(run_of("C2a"),),
        ci_seeds=(1,),
    )
    reference = reference_sessions(config)
    key = ("controls", "C2a", "", 1)
    assert list(reference) == [key]
    computed = reference[key]["readings"]
    reference[key] = reference[key] | {"readings": computed + 1}
    files, _ = with_reference(reference)
    results = tmp_path / "results"
    assert run_part("calibration", results, config, quiet)["ms5_usable"] is True
    with monkeypatch.context() as patched:
        part1_as(patched, files)
        entry = run_part("identity", results, config, quiet)
    assert entry["status"] == "failed" and entry["identity_failed"] is True
    identity = json.loads((results / "identity.json").read_text())
    assert identity["identical"] is False and identity["sessions_compared"] == 1
    assert identity["differences"] == [
        {
            "run": ["C2a", ""],
            "seed": 1,
            "field": "readings",
            "part1": computed + 1,
            "recomputed": computed,
        }
    ]
    for name in NAMES[2:]:
        with pytest.raises(Refused, match=r"F\.10 \(A\)"):
            run_part(name, results, config, quiet)
    with pytest.raises(Refused, match=r"F\.10 \(A\)"):
        run_part(
            "environment", results, config, quiet, out=tmp_path / "runner",
            runner="linux-arm64", attempt=1,
        )  # fmt: skip
    assert not (tmp_path / "runner").exists()
    manifest = manifest_of(results)
    assert [p["part"] for p in manifest["parts"]] == ["calibration", "identity"]
    assert followup_runs.remaining_parts(followup_runs.recorded(manifest)) == []


@pytest.fixture(scope="module")
def small_case(tmp_path_factory):
    """The orchestration's every part on the small case, run once for the
    tests that read what it wrote."""
    monkeypatch = pytest.MonkeyPatch()
    try:
        return every_part_on_a_small_case(tmp_path_factory.mktemp("small"), monkeypatch)
    finally:
        monkeypatch.undo()  # the stand-ins serve the computation only


DOI = "https://doi.org/10.5281/zenodo.1234567"


def committable(results: Path, repository: Path) -> list:
    """What the committed-artifact check reports on the follow-up's files
    meant for commit (every file beside the manifest), placed at the
    follow-up's location of a repository holding nothing else."""
    location = repository / "products/discovery-lab/results/followup-647"
    location.mkdir(parents=True, exist_ok=True)
    for path in results.iterdir():
        if path.is_file():
            shutil.copyfile(path, location / path.name)
    files = [p.relative_to(repository) for p in location.iterdir()]
    return lesson_checks._registered_results(repository, files)


def test_the_written_manifest_meets_the_committed_artifact_check_with_its_doi(
    small_case, tmp_path
):
    """Issue 664: the manifest the orchestration wrote, with the DOI
    recorded, passes the check of ADR 022 decision 8 for a follow-up
    location; before the DOI it is not committable."""
    written, manifest = small_case
    results = tmp_path / "results"
    shutil.copytree(written, results)
    before = committable(results, tmp_path / "before")
    assert {v.page for v in before} == {
        "products/discovery-lab/results/followup-647/manifest.yaml"
    }
    assert all("archived is not a DOI" in v.detail for v in before)
    # the fields the check requires of a follow-up's manifest
    for field in lesson_checks._FOLLOWUP_MANIFEST_FIELDS:
        assert manifest[field], field
    assert all(p["code"] for p in manifest["parts"])

    names = followup_runs.record_doi(DOI, results)
    assert committable(results, tmp_path / "after") == []
    # the compressed session files are committed and pass the check by the
    # SHA-256 of the committed (compressed) file
    location = tmp_path / "after/products/discovery-lab/results/followup-647"
    assert (location / "controls-identity-ss.json.gz").is_file()
    changed = location / "comparison-ms5-exploratory.json.gz"
    changed.write_bytes(
        followup_runs.compress(gzip.decompress(changed.read_bytes()) + b" ")
    )
    files = [p.relative_to(tmp_path / "after") for p in location.iterdir()]
    (problem,) = lesson_checks._registered_results(tmp_path / "after", files)
    assert problem.page.endswith("comparison-ms5-exploratory.json.gz")
    assert "SHA-256 differs" in problem.detail
    after = manifest_of(results)
    assert sorted(names) == sorted(
        n for n, e in after["files"].items() if e.get("archived") == DOI
    )
    # nothing but the archived entries' DOI changed
    for entry in after["files"].values():
        if entry.get("archived") == DOI:
            entry["archived"] = None
    assert after == manifest
    with pytest.raises(Refused, match="no second DOI"):
        followup_runs.record_doi("https://doi.org/10.5281/zenodo.7654321", results)


def test_the_doi_is_recorded_only_for_an_unchanged_archive_after_the_last_part(
    small_case, tmp_path
):
    written, manifest = small_case
    results = tmp_path / "results"
    shutil.copytree(written, results)
    with pytest.raises(Refused, match="not a DOI"):
        followup_runs.record_doi("10.5281/zenodo.1234567", results)
    archive = results / followup_runs.ARCHIVE_DIRECTORY
    target = archive / "fits-ms5-exploratory.jsonl.gz"
    kept = target.read_bytes()
    target.write_bytes(kept + b"x")
    with pytest.raises(Refused, match=r"fits-ms5-exploratory\.jsonl\.gz: .* bytes"):
        followup_runs.record_doi(DOI, results)
    target.write_bytes(kept[:-1] + bytes([kept[-1] ^ 1]))
    with pytest.raises(Refused, match="SHA-256 differs"):
        followup_runs.record_doi(DOI, results)
    target.unlink()
    with pytest.raises(Refused, match="missing"):
        followup_runs.record_doi(DOI, results)
    target.write_bytes(kept)
    # a part that can still run: the archive is published after the last
    shortened = manifest | {"parts": manifest["parts"][:-1]}
    followup_runs.write_manifest(results, shortened)
    with pytest.raises(Refused, match=r"after the last part.*divergences"):
        followup_runs.record_doi(DOI, results)
    assert manifest_of(results) == shortened  # a refusal changes nothing
    # after a failed identity check no later part can run
    stopped = manifest | {
        "parts": [
            p | {"identity_failed": True} if p["part"] == "identity" else p
            for p in manifest["parts"][:2]
        ]
    }
    followup_runs.write_manifest(results, stopped)
    assert followup_runs.remaining_parts(followup_runs.recorded(stopped)) == []
    followup_runs.record_doi(DOI, results)
    # the command line
    followup_runs.write_manifest(results, manifest)
    assert cli(["followup", "record-doi", "--results", str(results)]) == 2
    assert cli(["followup", "record-doi", "--doi", DOI, "--results", str(results)]) == 0
    assert cli(["followup", "record-doi", "--doi", DOI, "--results", str(results)]) == 2


def test_the_limits_are_reported_and_a_part_above_one_stops_the_orchestration(
    small_case, tmp_path, monkeypatch, capsys
):
    written, _ = small_case
    found = followup_runs.commit_limits(written)
    # the follow-up's committed files with part 1's, never an archived one
    assert found["within"] and found["total"] == sum(found["files"].values())
    assert set(found["files"]) >= {
        f"products/discovery-lab/results/registered/{n}"
        for n in ("calibration.json", "controls.json", "comparison.json")
    }
    shown = {Path(n).name for n in found["files"]}
    assert "primary.json" in shown and "manifest.yaml" not in shown
    assert not any(n.endswith(".jsonl.gz") for n in shown)
    assert (followup_runs.FILE_LIMIT, followup_runs.TOTAL_LIMIT) == (
        lesson_checks.REGISTERED_FILE_LIMIT,
        lesson_checks.REGISTERED_TOTAL_LIMIT,
    )
    assert cli(["followup", "limits", "--results", str(written)]) == 0
    assert "within: true" in capsys.readouterr().out

    # a part whose file is above the limit per file: recorded, reported, and
    # every later part refused for the owner; nothing is moved or dropped
    monkeypatch.setattr(followup_runs, "FILE_LIMIT", 100)
    fake_parts(monkeypatch, {"calibration": {"ms5_usable": True}})
    results = tmp_path / "results"
    entry = run_part("calibration", results, TINY, quiet)
    assert entry["limits"]["within"] is False
    assert (
        "products/discovery-lab/results/registered/controls.json"
        in (entry["limits"]["above"])
    )
    assert (results / "calibration.json").is_file()
    with pytest.raises(Refused, match="stopped for the owner"):
        run_part("identity", results, TINY, quiet)
    assert cli(["followup", "limits", "--results", str(results)]) == 1
    monkeypatch.setattr(
        followup_runs, "FILE_LIMIT", lesson_checks.REGISTERED_FILE_LIMIT
    )
    monkeypatch.setattr(followup_runs, "TOTAL_LIMIT", 1000)
    assert followup_runs.commit_limits(results)["total_above"] is True


def test_every_part_on_a_small_case(small_case):
    _, manifest = small_case
    assert [p["part"] for p in manifest["parts"]] == NAMES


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
    assert list(parts["secondary"]["summary"]) == ["MS5 exploratory"]


def test_the_summary_of_the_registered_secondary_results():
    """What a manifest would say of the committed ``secondary.json`` (Issue
    #672): C3 at k = 0.0064 fails and the hypothesis is not supported in all
    three sets. The file is read, nothing is computed or written."""
    path = REGISTERED.parent / "followup-647/secondary.json"
    summary = followup_runs.secondary_summary(json.loads(path.read_text()))
    shown = {
        name: (
            s["C3 at k = 0.0064"]["counts"]["decided F4"],
            s["C3 at k = 0.0064"]["passed"],
            round(s["hypothesis"]["p"], 3),
            s["hypothesis"]["supported"],
            s["controls"],
        )
        for name, s in summary.items()
    }
    ms5 = {"passed": 20, "failed": 3, "no_criterion": 1}
    assert shown == {
        "SS confirmatory": (
            31,
            False,
            0.999,
            False,
            {"passed": 23, "failed": 0, "no_criterion": 1},
        ),
        "MS5 confirmatory": (31, False, 0.066, False, ms5),
        "MS5 exploratory": (
            26,
            False,
            0.155,
            False,
            {"passed": 21, "failed": 2, "no_criterion": 1},
        ),
    }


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
    followup_runs.write_jsonl_gz(
        followup_runs.located(results, "recording-environment.jsonl.gz"), rows, {}
    )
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


# -- the compressed session files (the owner's decision of 2026-12-04) ----------------


def test_the_compressed_kinds_are_a_fixed_list_by_kind():
    for tag in (
        "identity-ss",
        "ss-confirmatory",
        "ms5-exploratory",
        "ms5-confirmatory",
    ):
        for kind in ("controls", "comparison"):
            name = f"{kind}-{tag}.json"
            assert followup_runs.compressed_kind(name), name
            assert followup_runs.committed_name(name) == name + ".gz"
            assert followup_runs.located(Path("r"), name) == Path("r") / (name + ".gz")
    for name in (
        "calibration-ms5.json",
        "identity.json",
        "same-data-exploratory.json",
        "primary.json",
        "secondary.json",
        "recording-platform.json",
        "divergence-mac.json",
        "divergence-x86.json",
        "environments.json",
        "divergences.json",
        "fits-ms5-exploratory.jsonl.gz",
        "controls-identity-ss.json.gz",
    ):
        assert not followup_runs.compressed_kind(name), name
        assert followup_runs.committed_name(name) == name


def test_the_compression_is_deterministic_and_exact():
    content = json.dumps({"entries": list(range(1000))}, indent=1).encode() + b"\n"
    packed = followup_runs.compress(content)
    assert followup_runs.compress(content) == packed
    assert gzip.decompress(packed) == content
    # no file name, the modification time 0 (RFC 1952: FLG and MTIME)
    assert packed[3] == 0 and packed[4:8] == b"\0\0\0\0"
    # the fixed level
    assert packed == gzip.compress(content, compresslevel=9, mtime=0)


ABOVE = 700_000  # above part 1's largest file (controls.json, 658,177 bytes)


def stopped_at_the_limits(tmp_path, monkeypatch):
    """The state of step 5b on 2026-12-04, on stand-ins: ``identity`` wrote
    its session files plain (the code before the owner's decision), one of
    them above the limit per file, and the limits rule stopped the later
    parts. Returns the results directory and the plain file's bytes."""
    content = (
        json.dumps({"entries": [{"seed": s, "outcome": "x"} for s in range(25000)]})
        + "\n"
    ).encode()
    assert len(content) > ABOVE

    def identity(ctx):
        (ctx.work / "controls-identity-ss.json").write_bytes(content)
        (ctx.work / "comparison-identity-ss.json").write_text('{"entries": []}\n')
        (ctx.work / "identity.json").write_text('{"identical": true}\n')
        return {"status": "completed"}

    fake_parts(monkeypatch, {"calibration": {"ms5_usable": True}, "identity": identity})
    monkeypatch.setattr(followup_runs, "FILE_LIMIT", 680_000)
    monkeypatch.setattr(followup_runs, "COMPRESSED_KINDS", ())  # the code before
    results = tmp_path / "results"
    run_part("calibration", results, TINY, quiet)
    entry = run_part("identity", results, TINY, quiet)
    assert entry["limits"]["within"] is False
    assert [Path(n).name for n in entry["limits"]["above"]] == [
        "controls-identity-ss.json"
    ]
    monkeypatch.undo()
    fake_parts(monkeypatch, {})
    monkeypatch.setattr(followup_runs, "FILE_LIMIT", 680_000)
    return results, content


def test_the_conversion_lifts_the_limits_stop_only_when_the_state_holds(
    tmp_path, monkeypatch, capsys
):
    results, content = stopped_at_the_limits(tmp_path, monkeypatch)
    with pytest.raises(Refused, match=r"not converted: .*controls-identity-ss\.json"):
        run_part("same-data-exploratory", results, TINY, quiet)
    before = manifest_of(results)
    plain = results / "controls-identity-ss.json"

    # refusals change nothing: a file differing from its entry, a file the
    # manifest does not name, a compressed file that exists already
    plain.write_bytes(content[:-1] + b" ")
    with pytest.raises(Refused, match=r"controls-identity-ss\.json: its SHA-256"):
        followup_runs.compress_files(results)
    plain.write_bytes(content)
    stray = results / "controls-stray.json"
    stray.write_text("{}\n")
    with pytest.raises(Refused, match=r"controls-stray\.json: not named"):
        followup_runs.compress_files(results)
    stray.unlink()
    (results / "comparison-identity-ss.json.gz").write_bytes(b"kept")
    with pytest.raises(Refused, match=r"comparison-identity-ss\.json\.gz: exists"):
        followup_runs.compress_files(results)
    (results / "comparison-identity-ss.json.gz").unlink()
    assert manifest_of(results) == before
    assert plain.read_bytes() == content
    assert not list(results.glob("*.gz"))

    # the conversion, by the command line
    assert cli(["followup", "compress", "--results", str(results)]) == 0
    assert "compressed 2 files" in capsys.readouterr().out
    after = manifest_of(results)
    assert not plain.exists() and not (results / "comparison-identity-ss.json").exists()
    packed = results / "controls-identity-ss.json.gz"
    assert gzip.decompress(packed.read_bytes()) == content
    old = before["files"]["controls-identity-ss.json"]
    new = after["files"]["controls-identity-ss.json.gz"]
    assert new == {
        "sha256": followup_runs.sha256(packed),
        "bytes": packed.stat().st_size,
        "part": "identity",
        "content_sha256": old["sha256"],
        "content_bytes": old["bytes"],
    }
    assert "controls-identity-ss.json" not in after["files"]
    # no other field changed; the parts' own records stay as written
    assert after["parts"] == before["parts"]
    assert {k: v for k, v in after.items() if k not in ("files", "conversions")} == {
        k: v for k, v in before.items() if k != "files"
    }
    kept = {n for n in before["files"] if not followup_runs.compressed_kind(n)}
    assert {n: after["files"][n] for n in kept} == {n: before["files"][n] for n in kept}
    (conversion,) = after["conversions"]
    assert [c["from"] for c in conversion["converted"]] == [
        "comparison-identity-ss.json",
        "controls-identity-ss.json",
    ]
    assert conversion["code"] == session._code_identity()
    assert len(conversion["commit"]) == 40 and conversion["at"]
    with pytest.raises(Refused, match="no plain file"):
        followup_runs.compress_files(results)
    assert cli(["followup", "compress", "--results", str(results)]) == 2

    # converted, but the total is still above a limit: still stopped
    monkeypatch.setattr(followup_runs, "TOTAL_LIMIT", 1000)
    with pytest.raises(Refused, match="now above: the total"):
        run_part("same-data-exploratory", results, TINY, quiet)
    monkeypatch.setattr(followup_runs, "TOTAL_LIMIT", 8 * 1024 * 1024)
    # the state holds: the next part runs
    entry = run_part("same-data-exploratory", results, TINY, quiet)
    assert entry["status"] == "completed" and entry["limits"]["within"]
    # the limits count the committed, compressed file
    sizes = {
        Path(n).name: v
        for n, v in followup_runs.commit_limits(results)["files"].items()
    }
    assert sizes["controls-identity-ss.json.gz"] == packed.stat().st_size
    assert "controls-identity-ss.json" not in sizes
