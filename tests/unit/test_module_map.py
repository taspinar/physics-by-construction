"""The module map of ``docs/modules/`` against the sources (Issue #676, D1).

The committed map must equal what the sources give, and the check must fail
on each way the map can go stale: a docstring changed without ``--write``, a
module without a docstring, a first sentence too long for one line, and a
package without a file.
"""

from pathlib import Path

import pytest

from pbc.authoring import modules
from pbc.authoring.modules import MAX_SENTENCE, REPO_ROOT, check, first_sentence, write


def test_the_committed_map_equals_the_sources():
    assert check() == []


def test_every_module_under_src_pbc_has_one_line_in_the_file_of_its_package():
    found = modules.modules()
    sources = sorted((REPO_ROOT / "src/pbc").rglob("*.py"))
    assert len(found) == len(sources)
    for module in found:
        text = (REPO_ROOT / "docs/modules" / f"{module.package}.md").read_text()
        assert text.count(f"- `{module.name}`: ") == 1, module.name


def test_the_top_level_modules_go_in_the_file_of_pbc():
    by_name = {m.name: m.package for m in modules.modules()}
    assert by_name["pbc"] == "pbc"
    assert by_name["pbc.figure_language"] == "pbc"
    assert by_name["pbc.mechanics"] == "mechanics"
    assert by_name["pbc.products.physics_lab.lab"] == "products"


@pytest.mark.parametrize(
    ("docstring", "expected"),
    [
        ("One line.", "One line."),
        ("Over\n    two lines.  And more.", "Over two lines."),
        ("Fixsen et al. measured it. Then more.", "Fixsen et al. measured it."),
        ("A rule, e.g. this one. Next.", "A rule, e.g. this one."),
        ("A file ``site/x.yaml``. Next.", "A file ``site/x.yaml``."),
        (
            "The flow (u . grad) u is advected. Next.",
            "The flow (u . grad) u is advected.",
        ),
        ("No full stop at all", "No full stop at all"),
        ("   ", None),
        (None, None),
    ],
)
def test_the_first_sentence(docstring, expected):
    assert first_sentence(docstring) == expected


@pytest.fixture
def tree(tmp_path) -> Path:
    """A small source tree and its written map, which a test may change."""
    source = tmp_path / "src/pbc"
    (source / "waves").mkdir(parents=True)
    (source / "__init__.py").write_text('"""The package."""\n')
    (source / "sample.py").write_text('"""A sample module.\n\nMore text."""\n\nX = 1\n')
    (source / "waves/__init__.py").write_text('"""Models of the waves course."""\n')
    (source / "waves/sound.py").write_text('"""Sound in a pipe."""\n')
    write(tmp_path)
    assert check(tmp_path) == []
    return tmp_path


def test_a_changed_docstring_is_reported_until_the_map_is_written(tree):
    path = tree / "src/pbc/sample.py"
    text = path.read_text()
    path.write_text('"""A changed first sentence."""\n' + text.split('"""', 2)[2])
    problems = check(tree)
    assert len(problems) == 1
    assert "docs/modules/pbc.md: region differs" in problems[0]
    assert "+- `pbc.sample`: A changed first sentence." in problems[0]
    write(tree)
    assert check(tree) == []


def test_a_module_without_a_docstring_is_reported(tree):
    (tree / "src/pbc/waves/undocumented.py").write_text("VALUE = 1\n")
    write(tree)
    assert check(tree) == ["pbc.waves.undocumented: no module docstring"]


def test_a_first_sentence_longer_than_the_limit_is_reported(tree):
    long = "A " + "very " * (MAX_SENTENCE // 5) + "long sentence."
    (tree / "src/pbc/waves/verbose.py").write_text(f'"""{long}"""\n')
    write(tree)
    assert check(tree) == [
        f"pbc.waves.verbose: first sentence has {len(long)} characters, "
        f"more than {MAX_SENTENCE}"
    ]


def test_a_package_without_a_file_is_reported_and_write_creates_it(tree):
    package = tree / "src/pbc/optics"
    package.mkdir()
    (package / "__init__.py").write_text('"""Models of an optics course."""\n')
    command = "uv run python -m pbc.authoring.modules --write"
    assert check(tree) == [f"docs/modules/optics.md: missing; run {command}"]
    write(tree)
    assert check(tree) == []
    text = (tree / "docs/modules/optics.md").read_text()
    assert text.startswith("# `pbc.optics`\n")
    assert "- `pbc.optics`: Models of an optics course." in text


def test_a_file_without_a_region_and_a_file_of_no_package_are_reported(tree):
    (tree / "docs/modules/waves.md").write_text("# `pbc.waves`\n\nNo region.\n")
    (tree / "docs/modules/optics.md").write_text("# `pbc.optics`\n")
    assert check(tree) == [
        "docs/modules/waves.md: no generated region 'modules'",
        "docs/modules/optics.md: no package of that name under src/pbc/",
    ]


def test_text_outside_the_region_is_kept_by_write(tree):
    path = tree / "docs/modules/waves.md"
    text = path.read_text()
    path.write_text(text + "\nA closing paragraph, written by hand.\n")
    (tree / "src/pbc/waves/new.py").write_text('"""A new module."""\n')
    write(tree)
    new = path.read_text()
    assert new.endswith("\nA closing paragraph, written by hand.\n")
    assert "- `pbc.waves.new`: A new module." in new
    assert (
        new.split("<!-- generated: modules -->")[0]
        == text.split("<!-- generated: modules -->")[0]
    )
