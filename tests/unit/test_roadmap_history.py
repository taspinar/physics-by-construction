"""The history of the roadmap, docs/roadmap-history/ (Issue #676, D2a).

Each file is a verbatim copy of a range of lines of ``docs/roadmap.md`` at a
named commit, behind two added lines. The test checks that form, not the copy
itself: CI does not depend on the full Git history (decision Q4 (a) of
2026-12-06), and the commands that repeat each copy are in the directory's
README and in the pull request that made it."""

import itertools
import re
from collections import defaultdict
from pathlib import Path

from support.kept_records import kept_files
from support.paths import REPO_ROOT

HISTORY = REPO_ROOT / "docs" / "roadmap-history"
ROADMAP = REPO_ROOT / "docs" / "roadmap.md"
SOURCE_LINE = re.compile(
    r"Copied unchanged from `docs/roadmap\.md` at ([0-9a-f]{40}),"
    r" lines ([0-9]+) to ([0-9]+)\.\n"
)
FEATURE_HEADING = re.compile(r"^#+ (F[0-9]+)\b", re.MULTILINE)


def copies() -> list[Path]:
    return sorted(p for p in HISTORY.glob("*.md") if p.name != "README.md")


def source(path: Path) -> tuple[str, int, int]:
    """The commit and the line range that a history file names."""
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    assert len(lines) >= 3, f"{path.name}: no copied text"
    assert lines[0].startswith("# Roadmap history: "), f"{path.name}: no heading"
    match = SOURCE_LINE.fullmatch(lines[1])
    assert match, f"{path.name}: line 2 does not name the commit and the lines"
    return match.group(1), int(match.group(2)), int(match.group(3))


def test_there_is_a_history():
    assert len(copies()) >= 20


def test_each_file_names_its_commit_and_holds_exactly_that_many_lines():
    for path in copies():
        _, first, last = source(path)
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        assert 1 <= first <= last
        assert len(lines) - 2 == last - first + 1, path.name
        assert lines[-1].endswith("\n"), path.name


def test_the_files_of_one_commit_hold_each_of_its_lines_once():
    """No range overlaps another of the same commit, and none leaves a gap:
    the copy of a commit is the whole roadmap of that day, every line in
    exactly one file."""
    ranges: dict[str, list[tuple[int, int, str]]] = defaultdict(list)
    for path in copies():
        commit, first, last = source(path)
        ranges[commit].append((first, last, path.name))
    for commit, found in ranges.items():
        found.sort()
        assert found[0][0] == 1, f"{commit}: line 1 is in no file"
        for (_, last, name), (first, _, following) in itertools.pairwise(found):
            assert first == last + 1, (
                f"{commit}: {name} and {following} overlap or leave a gap"
            )


def test_no_feature_heading_appears_twice_in_the_history():
    seen: dict[str, str] = {}
    for path in copies():
        for feature in FEATURE_HEADING.findall(path.read_text(encoding="utf-8")):
            assert feature not in seen, f"{feature} in {seen[feature]} and {path.name}"
            seen[feature] = path.name
    assert len(seen) >= 177


def test_every_feature_of_the_history_keeps_its_heading_in_the_roadmap():
    """Feature IDs are stable: the roadmap keeps one heading per feature,
    delivered or not (decision Q3 (a) of 2026-12-06), so the cycle's check of
    the IDs and scripts/create-feature-issue.sh find each one there."""
    in_roadmap = set(FEATURE_HEADING.findall(ROADMAP.read_text(encoding="utf-8")))
    in_history = {
        feature
        for path in copies()
        for feature in FEATURE_HEADING.findall(path.read_text(encoding="utf-8"))
    }
    assert in_history <= in_roadmap, sorted(in_history - in_roadmap)


def test_the_readme_lists_every_file():
    readme = (HISTORY / "README.md").read_text(encoding="utf-8")
    for path in copies():
        assert f"]({path.name})" in readme, path.name


# The SHA-256 of each history file as it was copied (Issue #676, D2a). The
# history is kept as it was written: a change to a file fails here, so that
# it cannot pass as an ordinary edit. A new copy adds its line.
FROZEN = {
    "after-the-phases.md": (
        "7362a4174d3629974dd54d067bc6faabadfca0f4cdd710bff125c7ca19c8423a"
    ),
    "overview.md": ("73a9d802574f3006078772acc1c1819d53300ab1ec7c84ea81935ae95dc9fe86"),
    "phase-01.md": ("a81535ad8143fe86804f85b51d47c6686cc4857574f631f829b5a701c00ffe93"),
    "phase-02.md": ("7a7176ace30fea0ed2cabfd5c059fb94bad2510c7e24f1fa8d8fa820ea288f9f"),
    "phase-03.md": ("a9801926d3e1ac2761fb585d0664f0d682085dd5dd7853d274c51517d03d8745"),
    "phase-04.md": ("dd7ef36d487a438c4185b8f2d3358a06c403ccd091c2a4300f6973981f6ac119"),
    "phase-05.md": ("b55b5eeac559c24804edb6769116e3b53386192180cf3c2fe759cdd17076a182"),
    "phase-06.md": ("6b03b134392e11b4bb741cffef5a2e0908083859ada59801021d6ad43c6fc243"),
    "phase-07.md": ("1a0baa22010863583fd3d7048786aba7714c2ac40242d5fc68729a1e4e04ab5b"),
    "phase-08.md": ("833b5333213275c24b443feaa1c0891f4d4163edb6152cdc07d9104f365decbc"),
    "phase-09.md": ("1dd7fb7a7c0fefce96ae6bbb727e89bc5a10c3c373365a509838a13b63767ba4"),
    "phase-10.md": ("2b2b088882e146e553b1c6cf4527b5445890a491eeaea6516664adb34a5020dc"),
    "phase-11.md": ("76706db23ce452e946f4ee23cd8ae08a2ec04d63825a852edb32ad46f05e5d9d"),
    "preamble.md": ("dabb958b046f88d74e2632b19c71544f3918f161667decc764caa29c2e9a6788"),
    "state-1-physics-next-phase.md": (
        "19f10d320098f34dbf49f487c0a3e5e73f248f4ed8808f47fe247b637481fd42"
    ),
    "state-2-final-curriculum.md": (
        "8efb6051176ed017ab823a98d2b60a9ea682decec9f13eeafc7577f870c149bd"
    ),
    "state-3-pbc-planning-change-four-workstreams.md": (
        "3f4cf29b3b4b7ff0b37e5c541dddd6e38ea1935885ae2d5eaaec81a1e8ca7174"
    ),
    "state-4-scientific-atelier-atlas.md": (
        "d4f18b2608265cc144cee447762483ba9b1e9a6b3271c3d267e0c2c8daf7f175"
    ),
    "state-5-risk-proportionate-workflow.md": (
        "72b4634526ecb08e49aa17dab500ac785bfea2feff463425226604891496784b"
    ),
    "state-6-site-navigation-and-atlas.md": (
        "c6c695f72f1fcd0e36298000e653d00150e6fdbf2121cf0833f6f6e0cf2bfe8f"
    ),
    "state-7-part-b-scientific-products-and-research.md": (
        "2f6a66fc42929e93795c3aebd76f8c82906ea1b51e85ad22e13291906379fe3c"
    ),
    "state-8-textbook-layer.md": (
        "3504b7ccaf6d9e537c54fc9f2c98bdd991cf9fd07162e9909761a6606d8abd6a"
    ),
    "state-9-teaching-by-construction.md": (
        "c51d9ea2eec5ed12bed9e9fbcd1bcdd6af6c8827973b803521090c5b9e013ae8"
    ),
}


def test_no_history_file_changed_and_none_is_unlisted():
    """Every file under the directory but a README, of any type and in any
    subdirectory, is one of FROZEN: scripts/review-feature.sh leaves all of
    them out of the reviewer's diff, so a file that is not a copy, a
    ``.csv`` or a file in a subdirectory, fails here too."""
    assert kept_files(HISTORY) == FROZEN
