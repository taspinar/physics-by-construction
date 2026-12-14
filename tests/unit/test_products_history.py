"""The history of the products document, docs/products-history/ (Issue #676, D3a).

Each file is a verbatim copy of a range of lines of ``docs/products.md`` at a
named commit, behind two added lines, made before the document was reduced to
the current state of the products (the owner's decision 5 of 2026-12-09,
requirements decision 45). The test checks that form and freezes each copy by
its SHA-256; it does not read Git (as decision Q4 (a) of 2026-12-06 has it
for the roadmap's history). The command that repeats each copy is in the
directory's README."""

import itertools
import re
from collections import defaultdict
from pathlib import Path

from support.kept_records import kept_files
from support.paths import REPO_ROOT

HISTORY = REPO_ROOT / "docs" / "products-history"
PRODUCTS = REPO_ROOT / "docs" / "products.md"
SOURCE_LINE = re.compile(
    r"Copied unchanged from `docs/products\.md` at ([0-9a-f]{40}),"
    r" lines ([0-9]+) to ([0-9]+)\.\n"
)


def copies() -> list[Path]:
    return sorted(p for p in HISTORY.glob("*.md") if p.name != "README.md")


def source(path: Path) -> tuple[str, int, int]:
    """The commit and the line range that a history file names."""
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    assert len(lines) >= 3, f"{path.name}: no copied text"
    assert lines[0].startswith("# Products history: "), f"{path.name}: no heading"
    match = SOURCE_LINE.fullmatch(lines[1])
    assert match, f"{path.name}: line 2 does not name the commit and the lines"
    return match.group(1), int(match.group(2)), int(match.group(3))


def test_there_is_a_history():
    assert len(copies()) == 20


def test_each_file_names_its_commit_and_holds_exactly_that_many_lines():
    for path in copies():
        _, first, last = source(path)
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        assert 1 <= first <= last
        assert len(lines) - 2 == last - first + 1, path.name
        assert lines[-1].endswith("\n"), path.name


def test_the_files_of_one_commit_hold_each_of_its_lines_once():
    """No range overlaps another of the same commit, and none leaves a gap:
    the copy of a commit is the whole document of that day, every line in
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


def test_each_copied_section_but_the_first_starts_at_a_heading():
    for path in copies():
        _, first, _ = source(path)
        third = path.read_text(encoding="utf-8").splitlines()[2]
        assert third.startswith("# " if first == 1 else "## "), path.name


def test_the_readme_lists_every_file_and_the_document_points_to_it():
    readme = (HISTORY / "README.md").read_text(encoding="utf-8")
    for path in copies():
        assert f"]({path.name})" in readme, path.name
    assert "products-history/README.md" in PRODUCTS.read_text(encoding="utf-8")


# The SHA-256 of each history file as it was copied (Issue #676, D3a). The
# history is kept as it was written: a change to a file fails here, so that
# it cannot pass as an ordinary edit. A new copy adds its line.
FROZEN = {
    "00-the-contract-the-slice-and-the-starter.md": (
        "5d668663db360e0da413d7738a24a822be35f6cc0380b51f38ed5da91596df9c"
    ),
    "01-decision-simulator-slice-f138.md": (
        "22128942e9c163ff6c67a61d1f4a88995b0f8c011704c24fc83fe33b3340c787"
    ),
    "02-decision-instrument-desk-spike-f140.md": (
        "ed5bf97452d13216b1e769b3d63c09d7c5ff1796492ae18fd1ca4d028d5c4ae4"
    ),
    "03-decision-physical-pilot-f140.md": (
        "65662fdc6bdfb1bd66939e32eacfb26f22d85bd6611fbc74ac9c0aec2f5561b5"
    ),
    "04-physics-lab-part-1-f145.md": (
        "0dd0ba4fd7741c2145fb2aae614f15f9aa71bdf38bf03465f269f6dceff67815"
    ),
    "05-decision-guided-route-f139.md": (
        "ec2ce81b8b37169e99492a9822852db6361363e321b125f6d02c6aba0d424852"
    ),
    "06-research-workspace-part-1-f155.md": (
        "3b20ad91a08c6e9c6e22f6961933a0e644dc06a832b204cd6da478bd32d2f667"
    ),
    "07-physics-lab-part-2-f145.md": (
        "2330e807a5f02144e0dd0141f9462d66995a95a76391006d60c394e2c9626fce"
    ),
    "08-research-workspace-part-2-f155.md": (
        "76732676d2d477989c4f3107ed6b5d9506af10488d9926c6e987c81d2f794e58"
    ),
    "09-physics-lab-part-3-f145.md": (
        "1c5025531ba8206543e929f844460480a1333c3c58b530fbafcaba43dcb63350"
    ),
    "10-research-workspace-part-2b-f155.md": (
        "de0c85510efdcb90b14ded6be09c11cc5f9e591fdd45295f7b61d3669a0c986a"
    ),
    "11-research-workspace-part-3-f155.md": (
        "3697960606f0531eb18390610019880d025af2f992bbc6a2607d0795c89c9b0d"
    ),
    "12-discovery-lab-part-1-f148.md": (
        "207cd1ac6cf40c55103467275222140d2082bcd711423a8b85005a64f2ebc1c1"
    ),
    "13-discovery-lab-parts-2a-2b-f148.md": (
        "8aa44861b127cf20733f6eeebdae346a96d2e238d9b373e86587ec463d5222ef"
    ),
    "14-discovery-lab-part-3-f148.md": (
        "936fed085f3a1064fa5683ac7abedbb58039a437a75d0bc106b7b47045e0f20e"
    ),
    "15-live-blind-run-preparation-644.md": (
        "287b091445ec70451ef7620c0d9b302f0a624e3eec76adaa6b7a56b684008ff4"
    ),
    "16-second-live-blind-run-699.md": (
        "17be82b4586af4c4e955f8494a9b63cb8e0d0b8997c9a73eb81bf474f9915ec2"
    ),
    "17-datasets-of-december-2026-644.md": (
        "215384dad65cc2d17ba569a606ee3e7cfab778f61ecabbd41ae1ce8e2a4e99c1"
    ),
    "18-testbench-part-1-f151.md": (
        "9c9b225db1f0168cbe2c31bb0e378e103af8ed2625de1c7b658f5d77b219fc55"
    ),
    "19-testbench-part-2-f151.md": (
        "6cde89c999df0d458218a835203d70d383d5a11ede8d7cc434879925cae6af89"
    ),
}


def test_no_history_file_changed_and_none_is_unlisted():
    """Every file under the directory but a README, of any type and in any
    subdirectory, is one of FROZEN, so a changed, added, or removed file
    fails here."""
    assert kept_files(HISTORY) == FROZEN
