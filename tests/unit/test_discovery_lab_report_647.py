"""Step 6 of the follow-up of F148 (Issue #647): the report reads the
committed results files as they are, and the addendum to registration 12
(the recorded track of part 2a under both fit methods) is its own text with
its own digest, beside the frozen registration and the earlier addenda.

Nothing here computes a registered quantity: the tests compare the
report's numbers with the committed files, and the addendum's copy with
the plan's text and its digest.
"""

import gzip
import hashlib
import json
import re
from pathlib import Path

import pytest

from pbc.products.discovery_lab import registration as rg

ROOT = Path(__file__).parents[2]
PRODUCT = ROOT / "products/discovery-lab"
RESULTS = PRODUCT / "results/followup-647"
REPORT = PRODUCT / "followup-647-report.md"
PLAN = ROOT / ".agents/plans/642-system-discovery-lab.md"


def results(name: str):
    path = RESULTS / name
    opener = gzip.open if name.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8") as handle:
        return json.load(handle)


def row(text: str, first: str) -> list[str]:
    """The cells after the first of the one table row that starts with
    ``first`` in the section of ``text`` given."""
    found = [line for line in text.splitlines() if line.startswith(f"| {first} |")]
    assert len(found) == 1, (first, found)
    return [c.strip() for c in found[0].strip().strip("|").split("|")][1:]


def numbers(cell: str) -> list[float]:
    """The numbers of a cell, without the confidence level "95 %"."""
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", cell.replace("95 %", ""))]


def section(heading: str) -> str:
    text = REPORT.read_text(encoding="utf-8")
    start = text.index(f"\n## {heading}")
    end = text.find("\n## ", start + 1)
    return text[start : end if end > 0 else None]


# -- the addendum to registration 12 ----------------------------------------------


def test_addendum_12_copy_matches_its_digest_and_the_plan():
    copied = (ROOT / rg.ADDENDUM_12_FILE).read_bytes()
    assert hashlib.sha256(copied).hexdigest() == rg.ADDENDUM_12_DIGEST
    earlier = (
        rg.DIGEST,
        rg.ADDENDUM_14_DIGEST,
        rg.ADDENDUM_5_DIGEST,
        rg.ADDENDUM_8_2_DIGEST,
        rg.FOLLOWUP_647_DIGEST,
    )
    assert rg.ADDENDUM_12_DIGEST not in earlier
    text = copied.decode()
    # it names every text it leaves unchanged by its digest
    assert all(d in text for d in earlier)
    # SS primary, MS5 secondary with its own calibration, the four
    # combinations labelled and presented apart, MS5's limits, 2a and 2b
    for value in (
        "SS, the registered fit",
        "stays the registered method of the recorded\ntrack",
        '"MS5, secondary method (Issue\n#647)"',
        "as rule F.3 of the follow-up's registration defines it",
        'never makes a candidate\n"accepted" where the primary does not',
        "(i) SS, unscaled: the primary, the outcome of record;",
        "(ii) SS, Birge-scaled",
        "(iii) MS5, unscaled",
        "(iv) MS5, Birge-scaled",
        "presented as the effect of neither",
        "4. MS5's limits, reported beside its results.",
        "Parts 2a and 2b may be delivered in one pull request",
    ):
        assert value in text, value
    if PLAN.is_file():  # the plan's text between its own markers is the copy
        lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
        begin = lines.index("<!-- addendum-12:begin -->\n")
        end = lines.index("<!-- addendum-12:end -->\n")
        assert "".join(lines[begin + 1 : end]).encode() == copied
        assert rg.ADDENDUM_12_DIGEST in "".join(lines[end : end + 4])
        for marker in ("registration", "addendum-14", "addendum-5", "addendum-8-2"):
            assert begin > lines.index(f"<!-- {marker}:end -->\n")


def test_addendum_12s_limits_are_the_committed_results():
    """Item 4 of the addendum quotes the follow-up's results; each number
    is the one in the committed files."""
    text = (ROOT / rg.ADDENDUM_12_FILE).read_text(encoding="utf-8")
    manifest = (RESULTS / "manifest.yaml").read_bytes()
    assert hashlib.sha256(manifest).hexdigest() in text
    primary = results("primary.json")
    assert round(primary["confirmatory"]["p"], 4) == 0.0045
    assert primary["confirmatory"]["supported"] is True
    assert round(primary["exploratory"]["p"], 2) == 0.25
    assert primary["exploratory"]["supported"] is False
    strict = {
        (g, m): v[m]["identical_strict"]
        for g, v in results("environments.json")["groups"].items()
        for m in ("SS", "MS5")
    }
    groups = ("linux-x86-64-avx512", "linux-x86-64-epyc-7763", "linux-arm64")
    ms5 = ", ".join(str(strict[(g, "MS5")]) for g in groups[:2])
    ss = ", ".join(str(strict[(g, "SS")]) for g in groups[:2])
    assert f"{ms5}, and {strict[(groups[2], 'MS5')]}" in text
    assert f"{ss}, and {strict[(groups[2], 'SS')]}" in text.replace("\n", " ")
    sides = {r["key"]: r for r in results("secondary.json")["thresholds_side_by_side"]}
    f4f2 = sides["F4|F2|transfer|5f872252fbfdcac5"]
    f2f4 = sides["F2|F4|transfer|5f872252fbfdcac5"]
    assert f"T(F4, F2) {f4f2['MS5']:.2f} against {f4f2['SS']:.2f}" in text
    assert f"{f2f4['MS5']:.3f} against {f2f4['SS']:,.1f}" in text.replace("\n", " ")


# -- the report against the committed files -----------------------------------------


@pytest.mark.parametrize("label", ["confirmatory", "exploratory"])
def test_the_reports_primary_is_the_files(label):
    primary = results("primary.json")[label]
    text = section("4. The primary outcome (F.6)")
    column = 0 if label == "confirmatory" else 1
    assert row(text, "n_plus (MS5 better)")[column] == str(primary["n_plus"])
    assert row(text, "n_minus (MS5 worse)")[column] == str(primary["n_minus"])
    assert row(text, "n_0 (equal)")[column] == str(primary["n_0"])
    assert row(text, "Total X (SS)")[column] == str(primary["total_ss"])
    assert row(text, "Total Y (MS5)")[column] == str(primary["total_ms5"])
    assert float(row(text, "p")[column]) == pytest.approx(primary["p"], rel=2e-3)
    verdict = (
        "supported" if primary["supported"] else "not supported at the registered level"
    )
    assert row(text, "Verdict")[column] == f"**{verdict}**"
    effect = numbers(row(text, "Effect: mean of X_s - Y_s per seed (of 21)")[column])
    assert effect == [primary["effect"], *primary["effect_interval"]]
    share = numbers(row(text, "Share n_plus / (n_plus + n_minus)")[column])
    expected = [primary["share"], *primary["share_interval"]]
    assert share == pytest.approx(expected, abs=5e-4)
    offset = 0 if label == "confirmatory" else 2
    for run, counts in primary["per_run"].items():
        cells = row(text, run)
        assert cells[offset : offset + 2] == [str(counts["SS"]), str(counts["MS5"])]


def test_the_reports_controls_are_the_files():
    secondary = results("secondary.json")
    sets = ("SS confirmatory", "MS5 confirmatory", "MS5 exploratory")
    text = section("5. The secondary results (F.8)")
    words = {True: "passed", False: "**failed**", None: None}
    for i, control in enumerate(secondary[sets[0]]["controls"]):
        cells = row(text, control["key"])[1:]
        for cell, name in zip(cells, sets, strict=True):
            entry = secondary[name]["controls"][i]
            assert entry["key"] == control["key"]
            word = words[entry["passed"]]
            if word is None:
                assert "passed" not in cell and "failed" not in cell
            else:
                assert cell.startswith(word), (control["key"], name, cell)
            for count in entry["counts"].values():
                assert re.search(rf"\b{count}\b", cell), (control["key"], name)
    for name in sets:
        c3 = secondary[name]["C3 at k = 0.0064"]
        assert c3["passed"] is False
        cells = row(text, "C3 k=0.00639297")
        assert cells[1 + sets.index(name)].startswith("**failed**")
        hypothesis = secondary[name]["hypothesis"]
        assert hypothesis["supported"] is False
    assert f"{secondary['ms5_T(F4,F2)']:.2f}" in text


def test_the_reports_environments_and_divergences_are_the_files():
    groups = results("environments.json")["groups"]
    text = section("6. Processor environments (F.9 ii)")
    for group in groups.values():
        assert group["examined"] is True
        for method in ("SS", "MS5"):
            found = group[method]
            strict, coarse = found["identical_strict"], found["identical_coarse"]
            needle = f"| {method} | {strict} | {coarse} |"
            assert needle in text, needle
    classes = results("divergences.json")["classes"]
    assert classes == {"a": 0, "b": 38, "c": 0}
    assert "(a) 0, **(b) 38**, and (c) 0" in section(
        "7. The archived adaptive-choice divergences (F.9 iii)"
    )


def test_the_report_names_both_code_identities_the_doi_and_the_empty_summary():
    import yaml

    manifest = yaml.safe_load((RESULTS / "manifest.yaml").read_text())
    text = REPORT.read_text(encoding="utf-8")
    codes = {p["part"]: p["code"] for p in manifest["parts"]}
    assert len(set(codes.values())) == 2
    for code in set(codes.values()):
        assert code in text
    assert codes["calibration"] == codes["identity"]
    later = [p for p, c in codes.items() if c != codes["calibration"]]
    assert len(later) == 11 and all(f"`{p}`" in text for p in later)
    dois = {f["archived"] for f in manifest["files"].values() if "archived" in f}
    assert dois == {"https://doi.org/10.5281/zenodo.24854562"}
    assert "<https://doi.org/10.5281/zenodo.24854562>" in text
    secondary = next(p for p in manifest["parts"] if p["part"] == "secondary")
    assert secondary["summary"] == {}
    assert "`summary: {}`" in text and "Issue #672" in text


def test_the_reports_part_1_digests_are_the_files():
    text = section("9. Part 1 unchanged (F.11)")
    for name in (
        "registration.md",
        "registration-addendum-14.md",
        "registration-addendum-5.md",
        "registration-addendum-8-2.md",
        "results/registered/calibration.json",
        "results/registered/controls.json",
        "results/registered/comparison.json",
        "results/registered/manifest.yaml",
    ):
        digest = hashlib.sha256((PRODUCT / name).read_bytes()).hexdigest()
        assert row(text, f"`{name}`") == [f"`{digest}`"], name
    assert rg.FOLLOWUP_647_DIGEST in text


def test_the_reports_bands_under_ms5s_T_are_the_run_files():
    """F.5's diagnostic for every C3 coupling (review 01 of step 6, MIN2):
    the band under MS5's own T is the band under part 1's T, and so is
    every verdict, as section 5 says."""
    text = section("5. The secondary results (F.8)")
    assert "`bands_under_the_sessions_T`" in text
    columns = {"confirmatory": 1, "exploratory": 2}
    short = {
        0.00639297: "k = 0.0064",
        0.00870936: "k = 0.0087",
        0.0118651: "k = 0.0119",
        0.0161642: "k = 0.0162",
    }
    for label, column in columns.items():
        entries = results(f"controls-ms5-{label}.json.gz")["entries"]
        c3 = [e for e in entries if e["key"].startswith("C3 ")]
        assert len(c3) == 12
        for entry in c3:
            own = entry["bands_under_the_sessions_T"]
            assert own["band"] == entry["band"], entry["key"]
            assert own["passed"] == entry["passed"], entry["key"]
            assert round(own["lambda_up"], 2) == 49.26
            assert round(own["T(F4,F2)"] / 2, 2) == 11.42
            name = short.get(round(entry["k"], 8))
            if name is not None:
                cells = row(text, name)
                assert cells[0] == entry["band"]
                assert cells[column] == ("passed" if entry["passed"] else "failed")


def test_the_report_answers_the_question_of_the_follow_up():
    """Neither negative result of part 1 is reversed under MS5 (review 01
    of step 6, M2); the numbers quoted are the files'."""
    secondary = results("secondary.json")
    report = REPORT.read_text(encoding="utf-8")
    readme = (PRODUCT / "README.md").read_text(encoding="utf-8")
    ms5 = ("MS5 confirmatory", "MS5 exploratory")
    decided = [secondary[n]["C3 at k = 0.0064"]["counts"]["decided F4"] for n in ms5]
    p = [secondary[n]["hypothesis"]["p"] for n in ms5]
    assert decided == [31, 26] and [round(x, 3) for x in p] == [0.066, 0.155]
    assert not any(
        secondary[n][k]["supported"] if k == "hypothesis" else secondary[n][k]["passed"]
        for n in ms5
        for k in ("hypothesis", "C3 at k = 0.0064")
    )
    for text in (report, readme):
        flat = " ".join(text.split())
        assert "31 and 26 of 40" in flat
        assert "p = 0.066 and 0.155" in flat
        assert "does not support that the start grid alone explains" in flat
    for heading in ("Summary", "10. What this report does not claim"):
        assert "neither negative result" in " ".join(section(heading).split())


def test_the_report_names_no_cause_of_the_f2_f4_threshold():
    """The two calibrations differ in fit method and code identity (review
    01 of step 6, M1); the report says the files do not settle which."""
    part1 = json.loads((PRODUCT / "results/registered/calibration.json").read_text())
    ms5 = results("calibration-ms5.json")
    assert part1["code"] != ms5["code"]
    text = " ".join(section("2. MS5's calibration (F.3)").split())
    assert part1["code"] in text and ms5["code"] in text
    assert "lies in the fits" not in text
    assert "do not establish whether the difference comes from the fits" in text


def test_addendum_12s_item_4_carries_the_reports_qualifiers():
    """Item 4 says that MS5 reverses neither negative result of part 1, and
    that the two calibration files also differ in their recorded code
    identity, SS's not recomputed (review 02 of step 6, S1); the numbers
    and identities are the files'."""
    text = " ".join((ROOT / rg.ADDENDUM_12_FILE).read_text(encoding="utf-8").split())
    item_4 = text[text.index("4. MS5's limits") : text.index("5. Parts 2a and 2b")]
    secondary = results("secondary.json")
    p = {
        n: secondary[n]["hypothesis"]["p"]
        for n in ("MS5 confirmatory", "MS5 exploratory")
    }
    assert not any(secondary[n]["hypothesis"]["supported"] for n in p)
    assert (
        f"is not supported either (p = {p['MS5 confirmatory']:.3f} on seeds 41 to 80 "
        f"and {p['MS5 exploratory']:.3f} on seeds 1 to 40)"
    ) in item_4
    assert "MS5 reverses neither negative result of part 1" in item_4
    part1 = json.loads((PRODUCT / "results/registered/calibration.json").read_text())
    ms5 = results("calibration-ms5.json")
    assert f"SS's records {part1['code']}, MS5's {ms5['code']}" in item_4
    assert "SS's calibration was not recomputed" in item_4
    assert item_4.rstrip().endswith("no registered analysis establishes the cause.")
