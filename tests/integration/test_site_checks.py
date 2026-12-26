"""The built-site checks report a site that violates them.

Each test writes a small site with one violation and runs the check that
tests/e2e runs on the real site. A clean site passes every check, so a
reported violation comes from the violation and not from the test setup.
"""

import html
import inspect
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path

import matplotlib.pyplot as plt
import pytest
from playwright.sync_api import Browser
from support import site_checks
from support.paths import REPO_ROOT
from support.site_checks import Violation
from support.site_server import SiteServer

from pbc.authoring.progress import STORAGE_KEY
from pbc.data import figure_provenance
from pbc.experiment import encode
from pbc.sample import damped_oscillation

BASE_PATH = "/sub-path/"
SITE_URL = "https://example.org" + BASE_PATH

_PAGE = """\
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Test page</title>
{head}
</head>
<body>
<main>
<h1>Test page</h1>
<p>Plain text. <a href="other.html#section">Another page</a>.</p>
{body}
</main>
</body>
</html>
"""

_PIXEL = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06"
    b"\x00\x00\x00\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9cc\xf8\xcf\xc0\xf0\x1f\x00"
    b"\x05\x00\x01\xff\x89\x99=\x1d\x00\x00\x00\x00IEND\xaeB`\x82"
)

Site = Callable[..., Path]


@pytest.fixture
def make_site(tmp_path: Path) -> Site:
    """Write a two-page site; ``head`` and ``body`` go into index.html."""

    def make(body: str = "", head: str = "", files: dict[str, str] | None = None):
        site = tmp_path / "site"
        site.mkdir()
        (site / "index.html").write_text(_PAGE.format(head=head, body=body))
        (site / "other.html").write_text(
            _PAGE.format(head="", body='<h2 id="section">Section</h2>')
        )
        (site / "pixel.png").write_bytes(_PIXEL)
        for name, content in (files or {}).items():
            (site / name).parent.mkdir(parents=True, exist_ok=True)
            (site / name).write_text(content)
        return site

    return make


@contextmanager
def served(site: Path) -> Iterator[SiteServer]:
    with SiteServer(site, BASE_PATH) as server:
        yield server


def rules(violations: list[Violation], page: str = "index.html") -> set[str]:
    return {violation.rule for violation in violations if violation.page == page}


def test_a_clean_site_passes_every_check(make_site: Site, browser: Browser):
    site = make_site(
        body='<img src="pixel.png" alt="A single pixel" width="1" height="1">'
    )

    assert site_checks.check_images(site) == []
    assert site_checks.check_static_origins(site, SITE_URL) == []
    assert site_checks.check_internal_links(site, BASE_PATH, SITE_URL) == []
    with served(site) as server:
        assert site_checks.check_requests_and_cookies(browser, server, site) == []
        assert (
            site_checks.check_readable_without_javascript(browser, server, site) == []
        )
        assert site_checks.check_no_horizontal_scroll(browser, server, site) == []
        assert site_checks.check_accessibility(browser, server, site) == []


def figure_label(status: str, dataset: str) -> str:
    return (
        f'<figure><figcaption><span class="figure-status" data-status="{status}"'
        f' data-dataset="{dataset}">{status}</span> A figure.</figcaption></figure>'
    )


@pytest.mark.parametrize("status", ["calibrated", "processed"])
def test_a_figure_of_a_measured_sample_with_a_measured_status_passes(
    make_site: Site, status: str
):
    site = make_site(body=figure_label(status, "npl-onwafer-sparameters"))

    assert site_checks.check_figure_datasets(site) == []


def test_a_calibrated_product_is_not_called_raw_measured(make_site: Site):
    site = make_site(body=figure_label("measured", "npl-onwafer-sparameters"))

    assert rules(site_checks.check_figure_datasets(site)) == {"figure-dataset"}


@pytest.mark.parametrize("status", ["simulated", "computed", "conceptual"])
def test_a_figure_of_a_measured_sample_labelled_simulated_is_reported(
    make_site: Site, status: str
):
    site = make_site(body=figure_label(status, "gw150914-strain"))

    violations = site_checks.check_figure_datasets(site)

    assert rules(violations) == {"figure-dataset"}
    assert f"labelled '{status}'" in site_checks.describe(violations)


def artifact_label(status: str, artifact: str | None) -> str:
    """A figure of the dataset that holds measurements and a modelled artifact."""
    extra = "" if artifact is None else f' data-artifact="{artifact}"'
    return (
        f'<figure><figcaption><span class="figure-status" data-status="{status}"'
        f' data-dataset="aalborg-submerged-bar"{extra}>{status}</span> A figure.'
        "</figcaption></figure>"
    )


@pytest.mark.parametrize(
    ("status", "artifact"),
    [("processed", "processed-measured"), ("simulated", "modelled-reference")],
)
def test_a_figure_with_the_status_of_the_artifact_it_shows_passes(
    make_site: Site, status: str, artifact: str
):
    site = make_site(body=artifact_label(status, artifact))

    assert site_checks.check_figure_datasets(site) == []


@pytest.mark.parametrize(
    ("status", "artifact", "text"),
    [
        # The measurements of a card that also holds a model are not simulated.
        ("simulated", "processed-measured", "labelled 'simulated'"),
        ("processed", "modelled-reference", "labelled 'processed'"),
        ("simulated", None, "does not say which artifact"),
        ("processed", None, "does not say which artifact"),
        ("simulated", "raw-measured", "no artifact of type raw-measured"),
    ],
)
def test_a_figure_of_a_card_with_a_model_is_held_to_its_artifact(
    make_site: Site, status: str, artifact: str | None, text: str
):
    violations = site_checks.check_figure_datasets(
        make_site(body=artifact_label(status, artifact))
    )

    assert rules(violations) == {"figure-dataset"}
    assert text in site_checks.describe(violations)


def model_label(status: str, dataset: str, extra: str = "") -> str:
    return (
        f'<figure><figcaption><span class="figure-status" data-status="{status}"'
        f' data-model-of="{dataset}"{extra}>{status}</span> A figure.</figcaption>'
        "</figure>"
    )


def test_a_figure_of_a_model_of_a_dataset_is_simulated(make_site: Site):
    site = make_site(body=model_label("simulated", "npl-onwafer-sparameters"))

    assert site_checks.check_figure_datasets(site) == []


@pytest.mark.parametrize(
    "label",
    [
        model_label("processed", "npl-onwafer-sparameters"),
        model_label("computed", "npl-onwafer-sparameters"),
        model_label("simulated", "no-such-dataset"),
        model_label(
            "simulated",
            "npl-onwafer-sparameters",
            ' data-dataset="npl-onwafer-sparameters"',
        ),
    ],
)
def test_a_model_figure_that_claims_to_show_data_is_reported(
    make_site: Site, label: str
):
    assert "figure-dataset" in rules(
        site_checks.check_figure_datasets(make_site(body=label))
    )


def test_a_figure_of_a_dataset_without_a_card_is_reported(make_site: Site):
    site = make_site(body=figure_label("processed", "no-such-dataset"))

    assert "no card for no-such-dataset" in site_checks.describe(
        site_checks.check_figure_datasets(site)
    )


def test_image_without_alt_text_is_reported(make_site: Site):
    site = make_site(body='<img src="pixel.png" width="1" height="1">')

    assert rules(site_checks.check_images(site)) == {"image-alt"}


def test_image_without_dimensions_is_reported(make_site: Site):
    site = make_site(body='<img src="pixel.png" alt="A single pixel">')

    assert rules(site_checks.check_images(site)) == {"image-dimensions"}


@pytest.mark.parametrize(
    "head, body",
    [
        ("", '<img src="https://cdn.example.com/a.png" alt="A" width="1" height="1">'),
        ('<script src="//cdn.example.com/library.js"></script>', ""),
        ('<link rel="stylesheet" href="https://fonts.example.com/css?family=A">', ""),
        ('<style>@import "https://fonts.example.com/font.css";</style>', ""),
        ("", '<p style="background: url(https://cdn.example.com/b.png)">Text</p>'),
    ],
    ids=["image", "script", "stylesheet", "css-import", "css-url"],
)
def test_resource_on_another_origin_is_reported_in_the_files(
    make_site: Site, head: str, body: str
):
    site = make_site(head=head, body=body)

    assert rules(site_checks.check_static_origins(site, SITE_URL)) == {"other-origin"}


def test_resource_on_another_origin_in_a_stylesheet_is_reported(make_site: Site):
    site = make_site(
        head='<link rel="stylesheet" href="style.css">',
        files={"style.css": '@font-face { src: url("https://fonts.example.com/a") }'},
    )

    assert rules(site_checks.check_static_origins(site, SITE_URL), "style.css") == {
        "other-origin"
    }


def test_link_to_another_site_is_not_a_resource(make_site: Site):
    site = make_site(body='<p><a href="https://example.com/">Elsewhere</a></p>')

    assert site_checks.check_static_origins(site, SITE_URL) == []


def test_request_to_another_origin_is_reported_and_blocked(
    make_site: Site, browser: Browser
):
    # The request is made by a script, so only loading the page can find it.
    site = make_site(
        body="<script>fetch('https://tracker.example.com/collect')"
        ".catch(() => {})</script>"
    )

    with served(site) as server:
        violations = site_checks.check_requests_and_cookies(browser, server, site)

    assert rules(violations) == {"other-origin"}
    assert "tracker.example.com" in violations[0].detail


def test_cookie_is_reported(make_site: Site, browser: Browser):
    site = make_site(body="<script>document.cookie = 'visitor=1'</script>")

    with served(site) as server:
        violations = site_checks.check_requests_and_cookies(browser, server, site)

    assert rules(violations) == {"cookie"}


def test_missing_resource_of_the_site_is_reported(make_site: Site, browser: Browser):
    site = make_site(head='<link rel="stylesheet" href="missing.css">')

    with served(site) as server:
        violations = site_checks.check_requests_and_cookies(browser, server, site)

    assert rules(violations) == {"failed-request"}


@pytest.mark.parametrize(
    "href",
    ["missing.html", "other.html#no-such-anchor", "/other.html"],
    ids=["missing-page", "missing-anchor", "host-root"],
)
def test_broken_internal_link_is_reported(make_site: Site, href: str):
    site = make_site(body=f'<p><a href="{href}">Link</a></p>')

    violations = site_checks.check_internal_links(site, BASE_PATH, SITE_URL)

    assert rules(violations) == {"internal-link"}


def test_content_that_needs_javascript_is_reported(make_site: Site, browser: Browser):
    site = make_site(
        body='<p id="late" style="display: none">Shown by a script.</p>'
        "<script>document.getElementById('late').style.display = 'block'</script>"
    )

    with served(site) as server:
        violations = site_checks.check_readable_without_javascript(
            browser, server, site
        )

    assert rules(violations) == {"no-javascript"}


_EMPTY = '<div id="late"></div>'
_LATE = "document.getElementById('late')"


@pytest.mark.parametrize(
    "body, created",
    [
        (
            f"{_EMPTY}<script>{_LATE}.textContent = 'Written by a script.'</script>",
            "text: Written by a script.",
        ),
        (
            f"{_EMPTY}<script>{_LATE}.innerHTML ="
            """ '<img src="pixel.png" alt="A pixel" width="1" height="1">'</script>""",
            "image: ",
        ),
        (
            f"{_EMPTY}<script>{_LATE}.innerHTML ="
            " '<math><mi>E</mi><mo>=</mo><mi>m</mi></math>'</script>",
            "equation: E=m",
        ),
        (
            f"{_EMPTY}<script>{_LATE}.append(document.createElement('canvas'))"
            "</script>",
            "drawing: canvas",
        ),
        (
            f"{_EMPTY}<script>fetch('pixel.png').then(() => {{"
            f" {_LATE}.textContent = 'Written after a request.' }})</script>",
            "text: Written after a request.",
        ),
        # Declared as an enhancement, but with nothing to read without scripts.
        (
            '<div id="late" data-enhancement></div>'
            f"<script>{_LATE}.textContent = 'No static content.'</script>",
            "text: No static content.",
        ),
        # The declaration itself needs a script.
        (
            f"{_EMPTY}<script>{_LATE}.dataset.enhancement = '';"
            f" {_LATE}.textContent = 'Declared by a script.'</script>",
            "text: Declared by a script.",
        ),
    ],
    ids=[
        "text",
        "image",
        "equation",
        "drawing",
        "after-a-request",
        "enhancement-without-static-content",
        "enhancement-declared-by-a-script",
    ],
)
def test_content_created_by_a_script_is_reported(
    make_site: Site, browser: Browser, body: str, created: str
):
    # The content is not in the page without scripts, so loading it only
    # without scripts cannot find it missing.
    site = make_site(body=body)

    with served(site) as server:
        violations = site_checks.check_readable_without_javascript(
            browser, server, site
        )

    assert rules(violations) == {"no-javascript"}
    assert all("only with scripts: " + created in v.detail for v in violations)
    # Once at desktop and once at phone width.
    assert len(violations) == 2


def test_script_may_add_to_a_declared_enhancement_of_static_content(
    make_site: Site, browser: Browser
):
    site = make_site(
        body='<figure id="figure" data-enhancement>'
        '<img src="pixel.png" alt="A single pixel" width="1" height="1">'
        "</figure>"
        "<script>document.getElementById('figure').append("
        "Object.assign(document.createElement('button'), {textContent: 'Play'}),"
        " document.createElement('canvas'))</script>"
    )

    with served(site) as server:
        violations = site_checks.check_readable_without_javascript(
            browser, server, site
        )

    assert violations == []


def test_page_wider_than_a_phone_or_a_tablet_is_reported(
    make_site: Site, browser: Browser
):
    site = make_site(body='<div style="width: 900px">A wide block.</div>')

    with served(site) as server:
        violations = site_checks.check_no_horizontal_scroll(browser, server, site)

    assert rules(violations) == {"horizontal-scroll"}
    # Wider than a phone and a tablet, with and without scripts; a desktop
    # screen holds it.
    assert sorted(v.detail.split(" on a ")[1][:6] for v in violations) == [
        "320px ",
        "320px ",
        "768px ",
        "768px ",
    ]


def test_image_cut_off_at_phone_width_is_reported(make_site: Site, browser: Browser):
    # The container clips the image, so the page itself does not scroll.
    site = make_site(
        body='<div style="overflow: hidden">'
        '<img src="pixel.png" alt="A wide image" width="900" height="10"></div>'
    )

    with served(site) as server:
        violations = site_checks.check_no_horizontal_scroll(browser, server, site)

    assert rules(violations) == {"image-overflow"}


def test_figure_or_caption_cut_off_while_its_image_fits_is_reported(
    make_site: Site, browser: Browser
):
    # The container clips both, so the page does not scroll, and each image
    # sits inside the screen.
    site = make_site(
        body='<div style="overflow: hidden">'
        '<figure style="width: 900px; margin: 0">'
        '<img src="pixel.png" alt="A small image" width="100" height="10">'
        "<figcaption>Wide figure</figcaption></figure>"
        '<figure style="margin: 0"><img src="pixel.png" alt="Another" '
        'width="100" height="10"><figcaption style="white-space: nowrap; '
        'width: 900px">Wide caption</figcaption></figure></div>'
    )

    with served(site) as server:
        violations = site_checks.check_no_horizontal_scroll(browser, server, site)

    assert rules(violations) == {"figure-overflow"}
    details = " ".join(v.detail for v in violations)
    assert 'figure "Wide figure"' in details
    assert 'figcaption "Wide caption"' in details


def test_wcag_violation_is_reported(make_site: Site, browser: Browser):
    site = make_site(
        body='<p style="color: #bbbbbb; background: #ffffff">Low contrast text.</p>'
    )

    with served(site) as server:
        violations = site_checks.check_accessibility(browser, server, site)

    assert rules(violations) == {"wcag:color-contrast"}


# --- Lesson constructs -------------------------------------------------------

_LABELLED = (
    '<div class="not-verified"><div class="not-verified-label">'
    "<p><strong>Not verified.</strong> Nothing checked this.</p></div>"
    "<p>A quoted value.</p></div>"
)


_SOURCE_TEXT = '<div class="excerpt-source"><p>Source: the file.</p></div>'


def _listing(source: str, text: str) -> str:
    return (
        f'<div class="excerpt"><div class="sourceCode" data-source="{source}">'
        f"<pre><code>{html.escape(text)}</code></pre></div>{_SOURCE_TEXT}</div>"
    )


def test_lesson_constructs_as_the_build_writes_them_pass(
    make_site: Site, browser: Browser
):
    # The text comes from Python's own reading of the function, the check
    # reads the file: two routes to the same source.
    site = make_site(
        body=_LABELLED
        + _listing(
            "pbc.sample:damped_oscillation", inspect.getsource(damped_oscillation)
        )
        + '<section id="assumptions" class="level2"><h2>Assumptions</h2></section>'
    )

    assert site_checks.check_sections(site, "index.html", ["assumptions"]) == []
    with served(site) as server:
        assert site_checks.check_not_verified_labels(browser, server, site) == []
        assert site_checks.check_displayed_code(browser, server, site, REPO_ROOT) == []


def _solution(content: str) -> str:
    return f"<details><summary>Solution to exercise 1</summary>{content}</details>"


def test_labelled_material_inside_a_closed_solution_passes(
    make_site: Site, browser: Browser
):
    # The label is not rendered while the solution is closed; it appears
    # together with the material when the reader opens the solution.
    site = make_site(body=_solution(_solution(_LABELLED)))

    with served(site) as server:
        assert site_checks.check_not_verified_labels(browser, server, site) == []


@pytest.mark.parametrize(
    "body",
    [
        '<div class="not-verified"><p>A quoted value.</p></div>',
        '<p>About <span class="not-verified">9.8</span> metres.</p>',
        _LABELLED.replace('"not-verified-label"', '"not-verified-label" hidden'),
        _LABELLED.replace("Not verified.", "Note."),
        _solution('<div class="not-verified"><p>A quoted value.</p></div>'),
        _solution(
            _LABELLED.replace('"not-verified-label"', '"not-verified-label" hidden')
        ),
        # The material is in the open and its label in a closed element.
        _LABELLED.replace(
            '<div class="not-verified-label">',
            '<details><div class="not-verified-label">',
        ).replace("</p></div><p>", "</p></div></details><p>"),
    ],
    ids=[
        "block",
        "phrase",
        "hidden-label",
        "label-with-other-text",
        "block-in-a-solution",
        "hidden-label-in-a-solution",
        "label-in-a-closed-element",
    ],
)
def test_not_verified_material_without_a_visible_label_is_reported(
    make_site: Site, browser: Browser, body: str
):
    site = make_site(body=body)

    with served(site) as server:
        violations = site_checks.check_not_verified_labels(browser, server, site)

    assert rules(violations) == {"not-verified-label"}


@pytest.mark.parametrize(
    "source, change",
    [
        ("pbc.sample:damped_oscillation", lambda text: text.replace("0.5", "0.25")),
        ("pbc.sample:damped_oscillation", lambda text: text.split('"""')[0]),
        ("pbc.sample:no_such_function", lambda text: text),
        ("json:dumps", lambda text: text),
    ],
    ids=["changed-value", "shortened", "unknown-object", "outside-the-package"],
)
def test_excerpt_that_differs_from_its_source_is_reported(
    make_site: Site, browser: Browser, source: str, change: Callable[[str], str]
):
    site = make_site(
        body=_listing(source, change(inspect.getsource(damped_oscillation)))
    )

    with served(site) as server:
        violations = site_checks.check_displayed_code(browser, server, site, REPO_ROOT)

    assert rules(violations) == {"excerpt"}


_REGION_MODULE = """\
# region: start
dt = 0.1
# endregion: start


def update(x, v, dt):
    # region: move
    x = x + v * dt
    v = v + dt
    # endregion: move
    return x, v


def settle(x):
    # region: damp
    x = 0.5 * x

    # endregion: damp
    return x
"""


def _mark(first: int, last: int, file_line: int, what: str = "lines") -> str:
    """The compact marker of the object's lines ``first`` to ``last``, which
    start on ``file_line`` of the file, as the build writes it: "(...)" on
    the screen, the lines for a screen reader and in the data attribute."""
    end = file_line + last - first
    where = (
        f"Line {file_line} is"
        if end == file_line
        else f"Lines {file_line} to {end} are"
    )
    return (
        f'<div class="excerpt-omission" data-omitted="{first}-{last}"'
        f' data-what="{what}"><p><span class="omission-mark" aria-hidden="true">'
        f'(...)</span> <span class="visually-hidden">{where} not shown.</span>'
        "</p></div>"
    )


def _header(text: str, replaces: str = "1-1", name: str = "pbc.example:update"):
    """A header generated above a selection, with its short label."""
    return (
        '<div class="excerpt-header">'
        f'<div class="sourceCode" data-signature="{name}"'
        f' data-replaces="{replaces}"><pre><code>{html.escape(text)}</code></pre>'
        '</div><div class="excerpt-label"><p>Shortened function</p></div></div>'
    )


def _annotated(
    source: str,
    text: str,
    anchors: list[str],
    header: str = "",
    before: str = "",
    after: str = "",
    **attributes: str,
) -> str:
    """An annotated listing as the build writes it: the header, the lines
    left out before, the marked lines, the lines left out after, and then
    the notes."""
    declared = "".join(f' data-{k}="{v}"' for k, v in attributes.items())
    # Each line shows its line number in _REGION_MODULE, as the build
    # numbers it; a text the module does not hold has none.
    shown, module = text.splitlines(), _REGION_MODULE.splitlines()
    start = next(
        (i + 1 for i in range(len(module)) if module[i : i + len(shown)] == shown),
        None,
    )
    lines = "".join(
        f'<span class="line{" marked" if line.strip() in anchors else ""}"'
        f"{'' if start is None else f' data-line="{start + i}"'}>"
        f"{html.escape(line)}</span>\n"
        for i, line in enumerate(shown)
    )
    notes = "".join(f'<li data-anchor="{a}">A note.</li>' for a in anchors)
    return (
        f'<div class="excerpt"><div class="excerpt-frame">{header}'
        f'<div class="excerpt-selection" data-source="{source}"{declared}>{before}'
        f"<pre><code>{lines}</code></pre>{after}</div></div>"
        f'<ol class="excerpt-notes">{notes}</ol>{_SOURCE_TEXT}</div>'
    )


@pytest.fixture
def repository(tmp_path: Path) -> Path:
    module = tmp_path / "repository" / "src" / "pbc"
    module.mkdir(parents=True)
    (module / "example.py").write_text(_REGION_MODULE)
    return tmp_path / "repository"


_MOVE = "    x = x + v * dt\n    v = v + dt"


def _violations(make_site: Site, browser: Browser, repository: Path, body: str):
    site = make_site(body=body)
    with served(site) as server:
        return site_checks.check_displayed_code(browser, server, site, repository)


def test_annotated_excerpt_of_a_region_and_of_lines_passes(
    make_site: Site, browser: Browser, repository: Path
):
    body = _annotated(
        "pbc.example:update",
        _MOVE,
        ["x = x + v * dt"],
        header=_header("def update(x, v, dt):"),
        before=_mark(2, 2, 7),
        after=_mark(5, 6, 10),
        region="move",
    ) + _annotated(
        "pbc.example:update",
        "    return x, v",
        [],
        header=_header("def update(x, v, dt):"),
        before=_mark(2, 5, 7),
        lines="6-6",
    )
    # A part of the module itself: the values an experiment starts from,
    # the lines before and after it of the file marked as left out.
    body += _annotated(
        "pbc.example:",
        "dt = 0.1",
        [],
        before=_mark(1, 1, 1),
        after=_mark(3, 19, 3),
        region="start",
    )

    assert _violations(make_site, browser, repository, body) == []


# The lines of ``update`` in _REGION_MODULE, which starts on line 6 of the
# file: 1 the def, 2 to 5 the region "move", 6 the return.
_UPDATE_FIRST_LINE = 6


def _part(lines: list[str], first: int) -> str:
    spans = "\n".join(
        f'<span class="line" data-line="{first + i}">{html.escape(line)}</span>'
        for i, line in enumerate(lines)
    )
    return f'<div class="sourceCode"><pre><code>{spans}</code></pre></div>'


def _selection(omission: str, numbers: tuple[int, int] = (6, 11)) -> str:
    """The selection lines 1 and 6 of ``update``, as the build writes it."""
    return (
        '<div class="excerpt"><div class="excerpt-frame"><div class="excerpt-selection"'
        ' data-source="pbc.example:update" data-lines="1-1,6-6">'
        f"{_part(['def update(x, v, dt):'], numbers[0])}"
        f"{omission}"
        f"{_part(['    return x, v'], numbers[1])}"
        f"</div></div>{_SOURCE_TEXT}</div>"
    )


_OMISSION = _mark(2, 5, 7)


def test_selection_with_accurate_markers_and_line_numbers_passes(
    make_site: Site, browser: Browser, repository: Path
):
    assert _violations(make_site, browser, repository, _selection(_OMISSION)) == []


@pytest.mark.parametrize(
    "body",
    [
        _selection(_OMISSION.replace("2-5", "2-4")),
        _selection(_OMISSION.replace("Lines 7 to 10", "Lines 7 to 9")),
        _selection(_OMISSION.replace('"lines"', '"docstring"')),
        _selection(""),
        _selection(_OMISSION, numbers=(6, 12)),
        _selection(_OMISSION).replace("1-1,6-6", "1-1,2-6"),
        # The sentence of F175 on the screen instead of the compact mark.
        _selection(_OMISSION.replace("(...)", "Lines 7 to 10 are not shown.")),
        _selection(_OMISSION.replace("(...)", "\u2026")),
    ],
    ids=[
        "marker-names-other-lines",
        "marker-text-names-other-lines",
        "lines-called-the-docstring",
        "no-marker",
        "wrong-line-number",
        "touching-ranges",
        "sentence-instead-of-the-mark",
        "ellipsis-instead-of-the-mark",
    ],
)
def test_selection_whose_markers_or_numbers_are_not_accurate_is_reported(
    make_site: Site, browser: Browser, repository: Path, body: str
):
    assert rules(_violations(make_site, browser, repository, body)) == {"excerpt"}


def _numbered_part(lines: list[str], numbers: list[int | None]) -> str:
    """A part whose lines show ``numbers``, None for a line without one."""
    spans = "\n".join(
        f'<span class="line"{"" if n is None else f' data-line="{n}"'}>'
        f"{html.escape(line)}</span>"
        for line, n in zip(lines, numbers, strict=True)
    )
    return f'<div class="sourceCode"><pre><code>{spans}</code></pre></div>'


_MOVE_LINES = ["    x = x + v * dt", "    v = v + dt"]


def _move_selection(first: list[int | None], move: list[int | None]) -> str:
    """The selection lines 1 and 3 to 4 of ``update`` (file lines 6, 8, 9),
    its lines numbered as ``first`` and ``move`` say."""
    return (
        '<div class="excerpt"><div class="excerpt-frame"><div class="excerpt-selection"'
        ' data-source="pbc.example:update" data-lines="1-1,3-4">'
        f"{_numbered_part(['def update(x, v, dt):'], first)}{_mark(2, 2, 7)}"
        f"{_numbered_part(_MOVE_LINES, move)}{_mark(5, 6, 10)}"
        f"</div></div>{_SOURCE_TEXT}</div>"
    )


def test_selection_whose_every_line_shows_its_number_passes(
    make_site: Site, browser: Browser, repository: Path
):
    body = _move_selection([6], [8, 9])

    assert _violations(make_site, browser, repository, body) == []


@pytest.mark.parametrize(
    "first, move",
    [([None], [None, None]), ([6], [None, None]), ([6], [8, None])],
    ids=["no-line-numbers", "a-part-without-numbers", "a-line-without-its-number"],
)
def test_selection_whose_line_numbers_are_missing_is_reported(
    make_site: Site,
    browser: Browser,
    repository: Path,
    first: list[int | None],
    move: list[int | None],
):
    # Review M2 of #536: a part without line-number markup is not a pass.
    violations = _violations(
        make_site, browser, repository, _move_selection(first, move)
    )

    assert rules(violations) == {"excerpt"}
    assert any("line numbers are not those" in v.detail for v in violations)


_WRAPPED_MODULE = """\
def shift(
    x,
    by=1.0,
):
    y = x + by
    return y
"""


def _wrapped_selection(header: str) -> str:
    """A selection of ``shift``, whose source writes its header over lines
    1 to 4, ending with its return line (6)."""
    return (
        '<div class="excerpt"><div class="excerpt-frame">'
        f"{header}"
        '<div class="excerpt-selection" data-source="pbc.wrapped:shift"'
        f' data-lines="{"1-4,6-6" if not header else "6-6"}">'
        + (
            ""
            if header
            else _numbered_part(_WRAPPED_MODULE.splitlines()[:4], [1, 2, 3, 4])
        )
        + _mark(5, 5, 5)
        + _numbered_part(["    return y"], [6])
        + f"</div></div>{_SOURCE_TEXT}</div>"
    )


def test_selection_with_a_wrapped_header_generated_on_one_line_passes(
    make_site: Site, browser: Browser, repository: Path
):
    (repository / "src" / "pbc" / "wrapped.py").write_text(_WRAPPED_MODULE)
    generated = _header(
        "def shift(x, by=1.0):", replaces="1-4", name="pbc.wrapped:shift"
    )

    body = _wrapped_selection(generated)
    assert _violations(make_site, browser, repository, body) == []


def test_selection_that_shows_a_header_over_several_lines_is_reported(
    make_site: Site, browser: Browser, repository: Path
):
    # Review M1 of #536: a header written one parameter per line is shown
    # generated on one line, not as the source writes it.
    (repository / "src" / "pbc" / "wrapped.py").write_text(_WRAPPED_MODULE)

    violations = _violations(make_site, browser, repository, _wrapped_selection(""))
    assert rules(violations) == {"excerpt"}
    assert any(
        "header of the selection is not on one line" in v.detail for v in violations
    )


def _region_selection(lines: str) -> str:
    """The region "damp" of ``settle`` (file line 14), which ends in a blank
    line, as a selection that declares ``lines``."""
    return (
        '<div class="excerpt"><div class="excerpt-frame">'
        f"{_header('def settle(x):', name='pbc.example:settle')}"
        '<div class="excerpt-selection"'
        f' data-source="pbc.example:settle" data-region="damp" data-lines="{lines}">'
        f"{_mark(2, 2, 15)}{_part(['    x = 0.5 * x'], 16)}{_mark(4, 6, 17)}"
        f"</div></div>{_SOURCE_TEXT}</div>"
    )


def test_region_that_ends_in_a_blank_line_declares_the_lines_it_shows(
    make_site: Site, browser: Browser, repository: Path
):
    # A listing shows no blank line at its end: the region is lines 3 to 3.
    assert _violations(make_site, browser, repository, _region_selection("3-3")) == []


def test_region_that_declares_its_trailing_blank_line_is_reported(
    make_site: Site, browser: Browser, repository: Path
):
    # Declaring the blank line too claims a line that the page does not show.
    reported = _violations(make_site, browser, repository, _region_selection("3-4"))
    assert rules(reported) == {"excerpt"}


_SIGNATURE = "def update(x, v, dt):"


def test_generated_signature_read_from_the_function_passes(
    make_site: Site, browser: Browser, repository: Path
):
    body = _signature_body(_SIGNATURE)

    assert _violations(make_site, browser, repository, body) == []


_UNITS_HEADER = "def update(x, v, dt):  # dt (s), return (m)"


def _units_body(text: str) -> str:
    """The return line of ``update`` once a docstring with units moved it to
    line 7 (file line 12), under the generated header ``text``."""
    return (
        f'<div class="excerpt"><div class="excerpt-frame">{_header(text)}'
        '<div class="excerpt-selection" data-source="pbc.example:update"'
        f' data-lines="7-7">{_mark(2, 6, 7)}'
        f"{_part(['    return x, v'], 12)}</div></div>{_SOURCE_TEXT}</div>"
    )


@pytest.mark.parametrize(
    "text, reported",
    [
        (_UNITS_HEADER, False),
        (_UNITS_HEADER.replace("(s)", "(ms)"), True),
        (_UNITS_HEADER.removesuffix(", return (m)"), True),
        ("def update(x, v, dt):", True),
    ],
    ids=["the-docstrings", "another-unit", "a-unit-left-out", "no-units"],
)
def test_generated_units_are_those_of_the_docstring(
    make_site: Site, browser: Browser, repository: Path, text: str, reported: bool
):
    (repository / "src" / "pbc" / "example.py").write_text(
        _REGION_MODULE.replace(
            "def update(x, v, dt):\n",
            'def update(x, v, dt):\n    """``dt`` (s) ``return`` (m)"""\n',
        )
    )

    found = _violations(make_site, browser, repository, _units_body(text))

    assert rules(found) == ({"excerpt"} if reported else set())


@pytest.mark.parametrize(
    "text, replaces",
    [
        (_SIGNATURE.replace("dt)", "dt=0.1)"), "1-1"),
        (_SIGNATURE.replace(" v,", ""), "1-1"),
        (_SIGNATURE + "  # dt (s)", "1-1"),
        (_SIGNATURE, "1-2"),
        # One parameter per line, as F175 wrote it, is not the compact header.
        ("def update(\n    x,\n    v,\n    dt,\n): ...", "1-1"),
    ],
    ids=[
        "typed-default",
        "missing-parameter",
        "invented-unit",
        "not-the-header",
        "one-parameter-per-line",
    ],
)
def test_generated_signature_that_is_not_the_functions_is_reported(
    make_site: Site, browser: Browser, repository: Path, text: str, replaces: str
):
    body = _signature_body(text, replaces)

    assert rules(_violations(make_site, browser, repository, body)) == {"excerpt"}


def _signature_body(text: str, replaces: str = "1-1") -> str:
    """A generated signature of ``update``, then its return line: lines 2 to
    5 between them are marked as left out."""
    return (
        f'<div class="excerpt"><div class="excerpt-frame">{_header(text, replaces)}'
        '<div class="excerpt-selection" data-source="pbc.example:update"'
        ' data-lines="6-6">'
        f"{_OMISSION}{_part(['    return x, v'], _UPDATE_FIRST_LINE + 5)}"
        f"</div></div>{_SOURCE_TEXT}</div>"
    )


_COMMIT = "a" * 40


def _full_function_link(text: str) -> str:
    return (
        '<div class="excerpt-source"><p><a class="source-link"'
        f' href="https://example.org/r/blob/{_COMMIT}/src/pbc/example.py#L6-L11"'
        ' data-source-name="pbc.example:update" data-path="src/pbc/example.py"'
        f' data-lines="6-11" data-commit="{_COMMIT}">{text}</a></p></div>'
    )


def test_selection_that_ends_with_the_full_function_link_passes(
    make_site: Site, browser: Browser, repository: Path
):
    body = _selection(_OMISSION).replace(
        _SOURCE_TEXT, _full_function_link("Full function on GitHub")
    )

    assert _violations(make_site, browser, repository, body) == []


@pytest.mark.parametrize(
    "body",
    [
        # The lines after the part are left out without a marker.
        _annotated(
            "pbc.example:update",
            _MOVE,
            [],
            header=_header(_SIGNATURE),
            before=_mark(2, 2, 7),
            region="move",
        ),
        # The lines before the part, after the header, likewise.
        _signature_body(_SIGNATURE).replace(_OMISSION, ""),
        # A fragment of a function without its header.
        _signature_body(_SIGNATURE).replace(_header(_SIGNATURE), ""),
        # A selection whose link says "Source" instead of the full function.
        _selection(_OMISSION).replace(_SOURCE_TEXT, _full_function_link("Source")),
    ],
    ids=["no-marker-at-the-end", "no-marker-at-the-start", "no-header", "source-link"],
)
def test_selection_that_is_not_displayed_compactly_is_reported(
    make_site: Site, browser: Browser, repository: Path, body: str
):
    assert rules(_violations(make_site, browser, repository, body)) == {"excerpt"}


_LINK = _full_function_link("Full function on GitHub")
_FRAME = '<div class="excerpt-frame">'


@pytest.mark.parametrize(
    "body, problem",
    [
        # The parts and the (...) lines without the frame around them.
        (
            _selection(_OMISSION)
            .replace(_FRAME, "")
            .replace(f"</div></div>{_SOURCE_TEXT}", f"</div>{_LINK}"),
            "the selection is not shown in one frame",
        ),
        # The generated header above the frame instead of at its top.
        (
            _signature_body(_SIGNATURE)
            .replace(_FRAME + _header(_SIGNATURE), _header(_SIGNATURE) + _FRAME)
            .replace(_SOURCE_TEXT, _LINK),
            "the generated header is outside the frame",
        ),
        # The link to the full function inside the frame, not under it.
        (
            _selection(_OMISSION).replace(
                f"</div></div>{_SOURCE_TEXT}", f"</div>{_LINK}</div>"
            ),
            "the link under the selection is inside its frame",
        ),
    ],
    ids=["no-frame", "header-outside", "link-inside"],
)
def test_selection_that_is_not_one_frame_is_reported(
    make_site: Site, browser: Browser, repository: Path, body: str, problem: str
):
    violations = _violations(make_site, browser, repository, body)

    assert rules(violations) == {"excerpt"}
    assert any(problem in violation.detail for violation in violations)


def test_excerpt_without_a_source_link_is_reported(
    make_site: Site, browser: Browser, repository: Path
):
    body = _selection(_OMISSION).replace(_SOURCE_TEXT, "")

    assert rules(_violations(make_site, browser, repository, body)) == {"excerpt"}


def _source_link(lines: str, path: str = "src/pbc/example.py", commit=_COMMIT) -> str:
    first, last = lines.split("-")
    return (
        f'<p><a class="source-link" href="https://example.org/r/blob/{commit}/'
        f'{path}#L{first}-L{last}" data-source-name="pbc.example:update"'
        f' data-path="{path}" data-lines="{lines}" data-commit="{commit}">'
        "Source</a></p>"
    )


def test_source_link_to_the_lines_of_its_object_passes(
    make_site: Site, browser: Browser, repository: Path
):
    assert _violations(make_site, browser, repository, _source_link("6-11")) == []


@pytest.mark.parametrize(
    "body",
    [
        _source_link("6-10"),
        _source_link("6-11", path="src/pbc/other.py"),
        _source_link("6-11").replace("#L6-L11", "#L1-L11"),
        _source_link("6-11", commit="main"),
        _source_link("6-11") + _source_link("6-11", commit="b" * 40),
    ],
    ids=["other-lines", "other-file", "address-differs", "no-commit", "two-commits"],
)
def test_source_link_that_does_not_open_its_lines_is_reported(
    make_site: Site, browser: Browser, repository: Path, body: str
):
    assert rules(_violations(make_site, browser, repository, body)) == {"excerpt"}


@pytest.mark.parametrize(
    "source, attributes",
    [
        ("pbc.example:update", {"region": "missing"}),
        ("pbc.example:update", {"lines": "5-9"}),
        ("pbc.example:", {"region": "missing"}),
        ("pbc.example:", {}),
    ],
    ids=["missing-region", "lines-past-the-end", "module-region", "whole-module"],
)
def test_excerpt_of_a_part_that_does_not_exist_is_reported(
    make_site: Site,
    browser: Browser,
    repository: Path,
    source: str,
    attributes: dict[str, str],
):
    body = _annotated(source, _MOVE, [], **attributes)

    violations = _violations(make_site, browser, repository, body)

    assert rules(violations) == {"excerpt"}


def test_notes_that_no_longer_match_the_source_are_reported(
    make_site: Site, browser: Browser, repository: Path
):
    # The page was built from a source that said "v = v + dt * 2"; the source
    # has changed since, so the note's line is gone.
    body = _annotated("pbc.example:update", _MOVE, ["v = v + dt * 2"], region="move")

    violations = _violations(make_site, browser, repository, body)

    assert rules(violations) == {"excerpt"}
    assert any("anchored to" in violation.detail for violation in violations)


def test_annotated_excerpt_that_differs_from_its_region_is_reported(
    make_site: Site, browser: Browser, repository: Path
):
    body = _annotated(
        "pbc.example:update", _MOVE.replace("dt", "step"), [], region="move"
    )

    assert rules(_violations(make_site, browser, repository, body)) == {"excerpt"}


@pytest.mark.parametrize(
    "body",
    [
        "<blockquote><p><code>{python} print(position)</code></p></blockquote>",
        "<p>The position is <code>{python} position</code> m.</p>",
    ],
    ids=["cell", "inline-expression"],
)
def test_cell_that_the_build_did_not_execute_is_reported(
    make_site: Site, browser: Browser, body: str
):
    site = make_site(body=body)

    with served(site) as server:
        violations = site_checks.check_displayed_code(browser, server, site, REPO_ROOT)

    assert rules(violations) == {"unexecuted-cell"}


def test_lesson_page_without_a_required_section_is_reported(make_site: Site):
    site = make_site(
        body='<section id="assumptions" class="level2"><h2>Assumptions</h2></section>'
        '<section id="code" class="level3"><h3>Code</h3></section>'
    )

    violations = site_checks.check_sections(site, "index.html", ["assumptions", "code"])

    assert [violation.detail for violation in violations] == [
        "no section with the identifier 'code'"
    ]


def test_lesson_without_a_built_page_is_reported(make_site: Site):
    site = make_site()

    violations = site_checks.check_sections(site, "lessons/x/index.html", ["code"])

    assert rules(violations, "lessons/x/index.html") == {"lesson-page"}


# --- Widgets -------------------------------------------------------------------


def test_a_widget_script_without_requests_or_storage_is_clean(make_site: Site):
    site = make_site(
        files={
            "widgets/w.js": "const ns = 'http://www.w3.org/2000/svg';\n"
            "// A comment with a space after the slashes.\n"
            "document.createElementNS(ns, 'svg');\n"
        }
    )

    assert site_checks.check_widget_sources(site) == []


@pytest.mark.parametrize(
    "source, kind",
    [
        ("new XMLHttpRequest();", "request"),
        ("navigator.sendBeacon('/x');", "request"),
        ("import('./other.js');", "request"),
        ("const url = 'https://example.org/lib.js';", "other origin"),
        ("const url = '//cdn.example.org/lib.js';", "other origin"),
        ("localStorage.setItem('a', 'b');", "browser storage"),
        ("document.cookie = 'a=b';", "browser storage"),
        ("indexedDB.open('db');", "browser storage"),
    ],
)
def test_a_widget_script_that_reaches_out_or_stores_is_reported(
    make_site: Site, source: str, kind: str
):
    site = make_site(files={"widgets/w.js": source})

    violations = site_checks.check_widget_sources(site)

    assert [v.rule for v in violations] == ["widget-source"]
    assert violations[0].detail.startswith(kind)


_WIDGET = (
    '<div id="w" data-widget="w" data-enhancement><p>Static text.</p>'
    '<input id="control" type="range" min="0" max="3" value="1"></div>'
    '<script src="widgets/w.js"></script>'
)


@pytest.mark.parametrize(
    "script, written",
    [
        ("localStorage.setItem('k', 'v');", "Storage.setItem(k, v)"),
        ("sessionStorage.setItem('k', 'v');", "Storage.setItem(k, v)"),
        ("localStorage.setItem('k', 'v'); localStorage.clear();", "Storage.setItem"),
        ("document.cookie = 'a=b';", "document.cookie = a=b"),
        ("indexedDB.open('db');", "indexedDB.open(db)"),
        # Only after the reader operates a control.
        (
            "document.getElementById('control').addEventListener("
            "'input', () => localStorage.setItem('k', 'v'));",
            "Storage.setItem(k, v)",
        ),
        # Only from a control the widget inserts after its first control is
        # operated: the drive operates controls added after the load too.
        (
            "document.getElementById('control').addEventListener('input', () => {"
            " if (document.getElementById('later')) return;"
            " const b = document.createElement('button'); b.id = 'later';"
            " b.textContent = 'later';"
            " b.addEventListener('click', () => localStorage.setItem('k', 'v'));"
            " document.getElementById('w').append(b); });",
            "Storage.setItem(k, v)",
        ),
        # Only from a control the widget adds once data it fetched after an
        # operation arrive (a load button of on-demand data): the drive waits
        # for the request before it looks for new controls.
        (
            "let asked = false;"
            "document.getElementById('control').addEventListener('input', async () => {"
            " if (asked) return; asked = true;"
            " await (await fetch(new URL('widgets/w.js', document.baseURI))).text();"
            " const b = document.createElement('button'); b.textContent = 'data';"
            " b.addEventListener('click', () => localStorage.setItem('k', 'v'));"
            " document.getElementById('w').append(b); });",
            "Storage.setItem(k, v)",
        ),
    ],
    ids=[
        "local-storage",
        "session-storage",
        "written-and-cleared",
        "cookie",
        "indexed-db",
        "on-input",
        "from-an-inserted-control",
        "from-a-control-after-fetched-data",
    ],
)
def test_a_widget_that_stores_something_is_reported(
    make_site: Site, browser: Browser, script: str, written: str
):
    site = make_site(body=_WIDGET, files={"widgets/w.js": script})

    with served(site) as server:
        violations = site_checks.check_widgets_store_nothing(browser, server, site)

    assert "widget-storage" in rules(violations)
    assert any(written in v.detail for v in violations)


def test_storage_the_page_itself_uses_is_not_blamed_on_the_widget(
    make_site: Site, browser: Browser
):
    # The site generator's own scripts keep state; the widget adds none.
    site = make_site(
        body=_WIDGET + "<script>localStorage.setItem('theme', 'dark')</script>",
        files={"widgets/w.js": "document.getElementById('w').dataset.on = '';"},
    )

    with served(site) as server:
        violations = site_checks.check_widgets_store_nothing(browser, server, site)

    assert violations == []


# The site's own enhancement, shaped like the learner panel's suggestions:
# each press of its button writes and inserts the next such button, as
# "Ignore" does on a lesson page (the failure of the full run on 685ce80).
_LEARNER_PANEL = (
    '<div id="p" data-enhancement><button id="t">t</button></div>'
    "<script>let n = 0; const press = (button) => button.addEventListener("
    "'click', () => { localStorage.setItem('ignored', String(++n));"
    " const next = document.createElement('button'); next.textContent = 'n';"
    " press(next); button.after(next); });"
    " press(document.getElementById('t'));</script>"
)


def test_controls_of_the_page_outside_a_widget_are_not_operated(
    make_site: Site, browser: Browser
):
    # The learner panel writes, as intended, when its controls are pressed;
    # the check operates widget controls only, so they are neither pressed
    # nor blamed on the widget, also when they follow the widget's control.
    site = make_site(
        body=_WIDGET + _LEARNER_PANEL,
        files={"widgets/w.js": "document.getElementById('w').dataset.on = '';"},
    )

    with served(site) as server:
        violations = site_checks.check_widgets_store_nothing(browser, server, site)

    assert violations == []


def test_the_drive_operates_widget_controls_only(make_site: Site, browser: Browser):
    site = make_site(body=_WIDGET + _LEARNER_PANEL)

    with served(site) as server:
        page = browser.new_page()
        page.goto(server.url + "index.html")
        count = site_checks.drive_controls(page)
        written = page.evaluate("localStorage.getItem('ignored')")
        page.close()

    assert count == 1
    assert written is None


_ADD_OUTSIDE = (
    "const b = document.createElement('button'); b.textContent = 'out';"
    " b.addEventListener('click', () => localStorage.setItem('k', 'v'));"
    " document.body.append(b);"
)


@pytest.mark.parametrize(
    "script",
    [
        _ADD_OUTSIDE,
        # Only once the widget's own control is operated.
        "document.getElementById('control').addEventListener('input', () => {"
        " if (!document.body.dataset.added) {"
        " document.body.dataset.added = '1'; " + _ADD_OUTSIDE + " } });",
    ],
    ids=["on-load", "when-operated"],
)
def test_a_control_a_widget_adds_outside_its_element_is_reported(
    make_site: Site, browser: Browser, script: str
):
    # A control outside the widget's element would escape the drive, which
    # operates controls inside a widget's element only: it is reported.
    site = make_site(body=_WIDGET, files={"widgets/w.js": script})

    with served(site) as server:
        violations = site_checks.check_widgets_store_nothing(browser, server, site)

    assert rules(violations) == {"widget-storage"}
    assert any("outside every widget's element" in v.detail for v in violations)


def test_a_widget_that_only_draws_is_not_reported(make_site: Site, browser: Browser):
    site = make_site(
        body=_WIDGET,
        files={
            "widgets/w.js": "document.getElementById('control')"
            ".addEventListener('input', () => { document.getElementById('w')"
            ".dataset.value = 'changed'; });"
        },
    )

    with served(site) as server:
        violations = site_checks.check_widgets_store_nothing(browser, server, site)

    assert violations == []


def test_a_page_without_an_enhancement_is_not_driven(make_site: Site, browser: Browser):
    # A page that writes storage but declares no widget is not this check's
    # business; the generic page checks apply to it.
    site = make_site(body="<script>localStorage.setItem('k', 'v')</script>")

    with served(site) as server:
        violations = site_checks.check_widgets_store_nothing(browser, server, site)

    assert violations == []


def test_a_widget_may_fetch_its_on_demand_data(make_site: Site):
    site = make_site(
        files={"widgets/w.js": "fetch(new URL('d.json', document.baseURI));"}
    )

    assert site_checks.check_widget_sources(site) == []


def test_a_learner_script_may_still_not_fetch(make_site: Site):
    site = make_site(files={"learner/l.js": "fetch('d.json');"})

    assert [v.rule for v in site_checks.check_learner_script_sources(site)] == [
        "learner-source"
    ]


# --- On-demand data -------------------------------------------------------------

_ONDEMAND_SCRIPT = (
    "const root = document.getElementById('w');"
    "const button = root.querySelector('button[data-loads-ondemand]');"
    "button.addEventListener('click', async () => {"
    "  const r = await fetch(new URL(root.dataset.ondemand, document.baseURI));"
    "  root.dataset.loaded = String((await r.text()).length);"
    "});"
)


def ondemand_site(make_site: Site, size: int = 1_000, script: str = _ONDEMAND_SCRIPT):
    return make_site(
        body='<div id="w" data-enhancement data-ondemand="d.json"><p>Static.</p>'
        '<button type="button" data-loads-ondemand>Load</button></div>'
        '<script src="widgets/w.js"></script>',
        files={"d.json": "[" + "0," * (size // 2) + "0]", "widgets/w.js": script},
    )


def test_on_demand_data_within_the_budget_is_clean(make_site: Site, browser: Browser):
    site = ondemand_site(make_site)

    assert site_checks.check_ondemand_budget(site, {"index.html": 100_000}) == []
    with served(site) as server:
        assert (
            site_checks.check_ondemand_loads_after_action(browser, server, site) == []
        )


def test_on_demand_data_over_its_budget_is_reported(make_site: Site):
    site = ondemand_site(make_site, size=5_000)

    assert rules(site_checks.check_ondemand_budget(site, budget=4_000)) == {
        "ondemand-budget"
    }


def test_everything_a_page_can_load_has_a_budget_too(make_site: Site):
    site = ondemand_site(make_site)

    violations = site_checks.check_ondemand_budget(
        site, {"index.html": 4_999_500}, everything=5_000_000
    )

    assert rules(violations) == {"ondemand-total"}


def test_on_demand_data_that_is_not_in_the_site_is_reported(make_site: Site):
    site = ondemand_site(make_site)
    (site / "d.json").unlink()

    assert rules(site_checks.check_ondemand_budget(site)) == {"ondemand-missing"}


@pytest.mark.parametrize("url", ["https://example.org/d.json", "//example.org/d.json"])
def test_on_demand_data_from_another_origin_is_reported(make_site: Site, url: str):
    site = make_site(body=f'<div data-ondemand="{url}"></div>')

    assert rules(site_checks.check_ondemand_budget(site)) == {"ondemand-origin"}


def test_data_that_loads_before_any_action_is_reported(
    make_site: Site, browser: Browser
):
    eager = (
        "fetch(new URL(document.getElementById('w').dataset.ondemand,"
        " document.baseURI));"
    )
    site = ondemand_site(make_site, script=eager)

    with served(site) as server:
        violations = site_checks.check_ondemand_loads_after_action(
            browser, server, site
        )

    assert "ondemand-early" in rules(violations)


def test_a_button_that_loads_nothing_is_reported(make_site: Site, browser: Browser):
    site = ondemand_site(make_site, script="")

    with served(site) as server:
        violations = site_checks.check_ondemand_loads_after_action(
            browser, server, site
        )

    assert rules(violations) == {"ondemand-not-loaded"}


def test_data_without_a_button_to_ask_for_it_is_reported(
    make_site: Site, browser: Browser
):
    site = make_site(body='<div data-ondemand="d.json"></div>', files={"d.json": "[]"})

    with served(site) as server:
        violations = site_checks.check_ondemand_loads_after_action(
            browser, server, site
        )

    assert rules(violations) == {"ondemand-no-action"}


# --- Learner state --------------------------------------------------------------

_KEY = STORAGE_KEY
_STATE = '{"version":1,"lessons":{"a":{"completed":true}}}'
_BUTTON = (
    '<button id="go" type="button">Go</button><script src="learner/s.js"></script>'
)


def store(extra: str = "") -> str:
    """A learner script that stores the state when the button is pressed."""
    return (
        "document.getElementById('go').addEventListener('click', () => {"
        f"localStorage.setItem({_KEY!r}, {_STATE!r});{extra}}});"
    )


def press(page) -> None:
    page.click("#go")


def stays_local(site: Path, browser: Browser) -> list[Violation]:
    with served(site) as server:
        return site_checks.check_learner_state_stays_local(
            browser, server, "index.html", press
        )


def test_a_learner_script_that_only_uses_local_storage_is_clean(make_site: Site):
    site = make_site(files={"learner/s.js": store()})

    assert site_checks.check_learner_script_sources(site) == []


@pytest.mark.parametrize(
    "source, kind",
    [
        ("fetch('/state');", "request"),
        ("navigator.sendBeacon('/state', 'x');", "request"),
        ("const url = 'https://example.org/x';", "other origin"),
        ("sessionStorage.setItem('a', 'b');", "other storage"),
        ("document.cookie = 'a=b';", "other storage"),
        ("indexedDB.open('db');", "other storage"),
    ],
)
def test_a_learner_script_that_reaches_out_or_keeps_data_elsewhere_is_reported(
    make_site: Site, source: str, kind: str
):
    site = make_site(files={"learner/s.js": source})

    violations = site_checks.check_learner_script_sources(site)

    assert [v.rule for v in violations] == ["learner-source"]
    assert violations[0].detail.startswith(kind)


def test_state_kept_in_local_storage_alone_passes(make_site: Site, browser: Browser):
    site = make_site(body=_BUTTON, files={"learner/s.js": store()})

    assert stays_local(site, browser) == []


@pytest.mark.parametrize(
    "extra, rule",
    [
        (f"fetch('/beacon?state=' + encodeURIComponent({_STATE!r}));", "state-request"),
        (f"fetch('/beacon?k=' + {_KEY!r});", "state-request"),
        ("fetch('/beacon', {method: 'POST', body: 'x'});", "state-request"),
        ("document.cookie = 'state=1';", "state-cookie"),
        ("indexedDB.open('state');", "state-elsewhere"),
    ],
    ids=["state-in-url", "key-in-url", "post", "cookie", "indexed-db"],
)
def test_state_that_leaves_local_storage_is_reported(
    make_site: Site, browser: Browser, extra: str, rule: str
):
    site = make_site(body=_BUTTON, files={"learner/s.js": store(extra)})

    assert rule in {v.rule for v in stays_local(site, browser)}


def test_a_page_that_stores_nothing_is_reported(make_site: Site, browser: Browser):
    site = make_site(body=_BUTTON, files={"learner/s.js": "// nothing"})

    assert {v.rule for v in stays_local(site, browser)} == {"state-stored"}


# --- Keyboard pass and payload ------------------------------------------------

_NAVIGATED_PAGE = """\
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Test page</title>
<style>
  .skip-link {{ position: absolute; top: 0; left: 0; transform: translateY(-300%); }}
  .skip-link:focus {{ transform: none; }}
  .navbar {{ background: #517699; padding: 1rem; }}
  .navbar a {{ color: #ffffff; }}
  .navbar a:focus-visible {{ {navigation_focus} }}
  .skip-link:focus-visible {{ outline: 3px solid #00429d; }}
</style></head>
<body>
{skip_link}
<nav class="navbar">
  <a href="index.html">One</a> <a href="index.html">Two</a>
  <a href="index.html">Three</a> <a href="index.html">Four</a>
  <a href="index.html">Five</a>
</nav>
<main id="quarto-document-content" {target_focus}><h1>Test page</h1><p>Text.</p>
<a href="index.html">A link in the content</a></main>
</body>
</html>
"""

_SKIP_LINK = '<a class="skip-link" href="#quarto-document-content">Skip</a>'
_RING = "outline: 3px solid #ffffff; outline-offset: 2px;"


def navigated_site(make_site: Site, **fields: str) -> Path:
    values = {
        "skip_link": _SKIP_LINK,
        "navigation_focus": _RING,
        "target_focus": 'tabindex="-1"',
        **fields,
    }
    page = _NAVIGATED_PAGE.format(**values)
    return make_site(files={"index.html": page, "other.html": page})


def test_a_skip_link_and_a_visible_navigation_focus_pass_the_keyboard_pass(
    make_site: Site, browser: Browser
):
    site = navigated_site(make_site)

    with served(site) as server:
        assert site_checks.check_keyboard_navigation(browser, server, site) == []


def test_a_page_without_a_skip_link_is_reported(make_site: Site, browser: Browser):
    site = navigated_site(make_site, skip_link="")

    with served(site) as server:
        violations = site_checks.check_keyboard_navigation(browser, server, site)

    assert rules(violations) == {"skip-link"}
    assert "is not the first tab stop" in violations[0].detail


def test_a_second_skip_link_is_reported(make_site: Site, browser: Browser):
    second = (
        '<a id="quarto-skip-link" class="visually-hidden-focusable" '
        'href="#quarto-document-content">Skip</a>'
    )
    site = navigated_site(make_site, skip_link=_SKIP_LINK + second)

    with served(site) as server:
        violations = site_checks.check_keyboard_navigation(browser, server, site)

    assert rules(violations) == {"skip-link"}
    assert "2 times" in violations[0].detail


def test_a_skip_link_target_that_cannot_take_focus_is_reported(
    make_site: Site, browser: Browser
):
    site = navigated_site(make_site, target_focus="")

    with served(site) as server:
        violations = site_checks.check_keyboard_navigation(browser, server, site)

    assert rules(violations) == {"skip-link"}
    assert any("keyboard focus" in v.detail for v in violations)


def test_a_skip_link_that_stays_off_the_screen_is_reported(
    make_site: Site, browser: Browser
):
    site = navigated_site(make_site)
    page = (site / "index.html").read_text().replace("transform: none;", "")
    (site / "index.html").write_text(page)

    with served(site) as server:
        violations = site_checks.check_keyboard_navigation(browser, server, site)

    assert rules(violations) == {"skip-link"}
    assert "off the screen" in violations[0].detail


@pytest.mark.parametrize(
    "focus",
    [
        "outline: none;",
        "outline: 3px solid #5a82a5;",
        "outline: 1px solid #ffffff;",
    ],
    ids=["no ring", "low contrast", "thin"],
)
def test_a_navigation_focus_ring_that_is_missing_faint_or_thin_is_reported(
    make_site: Site, browser: Browser, focus: str
):
    site = navigated_site(make_site, navigation_focus=focus)

    with served(site) as server:
        violations = site_checks.check_keyboard_navigation(browser, server, site)

    assert rules(violations) == {"navigation-focus"}


def test_payload_over_the_budget_is_reported(make_site: Site, browser: Browser):
    site = make_site(
        head='<link rel="stylesheet" href="big.css">',
        files={"big.css": "/*" + "x" * 2_000 + "*/"},
    )

    with served(site) as server:
        sizes = site_checks.measure_payloads(browser, server, site)

    assert sizes["index.html"] > 2_000
    assert site_checks.check_payload(sizes) == []
    assert rules(site_checks.check_payload(sizes, budget=2_000)) == {"payload"}


@pytest.mark.parametrize(
    ("page_size", "reported"),
    [
        (3_500_000 - 1_000, set()),
        (site_checks.PATH_PAGE_BUDGET - 1_000, set()),
        (site_checks.PATH_PAGE_BUDGET - 999, {"payload"}),
        (4_022_544, {"payload"}),
        (4_500_000, {"payload"}),
    ],
    ids=["over 3 MB", "at 4 MB", "one byte over", "the PNG previews", "well over"],
)
def test_the_path_page_with_its_previews_has_a_budget_of_4_mb(
    tmp_path: Path, page_size: int, reported: set[str]
):
    # The decision of 2026-10-23 (Issue #264): the learning path page with its
    # previews may load 4 MB; every other page keeps 3 MB. The temporary
    # 4.5 MB of Issue #318 ended with the lighter previews of Issue #319: the
    # 4,022,544 bytes measured at 75 lessons with PNG previews are over it.
    preview_dir = tmp_path / "previews"
    preview_dir.mkdir()
    (preview_dir / "lesson.svg").write_bytes(b"x" * 1_000)
    sizes = {"path/index.html": page_size}

    violations = site_checks.check_path_payload_with_previews(sizes, tmp_path)

    assert site_checks.PATH_PAGE_BUDGET == 4_000_000
    assert site_checks.PAYLOAD_BUDGET == 3_000_000
    assert rules(violations, page="path/index.html") == reported


def test_a_file_that_pages_share_counts_for_each_of_them(
    make_site: Site, browser: Browser
):
    """Whatever the order of the pages: each is measured as the first page a
    reader opens, so the result does not depend on what the browser kept."""
    page = (
        '<html><head><link rel="stylesheet" href="big.css"></head>'
        "<body><main>x</main></body></html>"
    )
    site = make_site(
        head='<link rel="stylesheet" href="big.css">',
        files={"big.css": "/*" + "x" * 5_000 + "*/", "second.html": page},
    )

    with served(site) as server:
        sizes = site_checks.measure_payloads(browser, server, site)

    assert sizes["index.html"] > 5_000
    assert sizes["second.html"] > 5_000


# --- Search --------------------------------------------------------------------

_SEARCH_BOX = '<div id="quarto-search"><input aria-label="Search"></div>'
_RESULTS = '<div id="quarto-search-results"></div>'


def _search_script(extra: str = "", href: str = "lesson/index.html?q=x#a") -> str:
    return (
        "<script>document.querySelector('#quarto-search input')"
        ".addEventListener('input', () => {"
        f"{extra}"
        "document.getElementById('quarto-search-results').innerHTML ="
        f'\'<div class="aa-Item"><a href="{href}">Lesson</a></div>\';'
        "});</script>"
    )


def _search(make_site: Site, browser: Browser, script: str) -> list[Violation]:
    site = make_site(body=_SEARCH_BOX + _RESULTS + script)
    with served(site) as server:
        return site_checks.check_search_finds_a_lesson(
            browser, server, site, "index.html", "x", "lesson/index.html"
        )


def test_a_search_that_finds_the_lesson_passes(make_site: Site, browser: Browser):
    assert _search(make_site, browser, _search_script()) == []


def test_a_search_that_does_not_list_the_lesson_is_reported(
    make_site: Site, browser: Browser
):
    violations = _search(make_site, browser, _search_script(href="other/index.html"))

    assert rules(violations) == {"search"}


@pytest.mark.parametrize(
    "extra, rule",
    [
        ("localStorage.setItem('recent', 'x');", "search-storage"),
        ("document.cookie = 'recent=x';", "search-storage"),
        ("fetch('https://search.example.com/q');", "other-origin"),
    ],
    ids=["storage", "cookie", "other-origin"],
)
def test_a_search_that_stores_or_reaches_out_is_reported(
    make_site: Site, browser: Browser, extra: str, rule: str
):
    violations = _search(make_site, browser, _search_script(extra))

    assert rule in rules(violations)


def test_storage_the_page_wrote_before_the_search_is_not_blamed_on_it(
    make_site: Site, browser: Browser
):
    script = "<script>localStorage.setItem('tabs', 'x')</script>" + _search_script()

    assert _search(make_site, browser, script) == []


def _fallback(make_site: Site, browser: Browser, body: str) -> list[Violation]:
    site = make_site(body=body, files={"path/index.html": "<p>Path</p>"})
    with served(site) as server:
        return site_checks.check_search_falls_back_without_javascript(
            browser, server, site, "path/index.html"
        )


def test_a_control_replaced_by_the_path_link_passes_without_javascript(
    make_site: Site, browser: Browser
):
    body = (
        '<div id="quarto-search"><noscript>'
        '<a href="path/index.html">Learning path</a></noscript>'
        "<script>document.getElementById('quarto-search').append("
        "document.createElement('input'))</script></div>"
    )

    assert rules(_fallback(make_site, browser, body)) == set()


@pytest.mark.parametrize(
    "body",
    [
        '<div id="quarto-search"><input aria-label="Search"></div>',
        '<div id="quarto-search"></div>',
        '<div id="quarto-search"><noscript><a href="other.html">Elsewhere</a>'
        "</noscript></div>",
    ],
    ids=["control-without-script", "empty-place", "link-elsewhere"],
)
def test_a_search_control_without_the_fallback_is_reported(
    make_site: Site, browser: Browser, body: str
):
    assert rules(_fallback(make_site, browser, body)) == {"search-fallback"}


def test_a_page_without_search_needs_no_fallback(make_site: Site, browser: Browser):
    assert _fallback(make_site, browser, "") == []


# --- The atlas module (F126, F133) ---------------------------------------------


def _atlas_modules(atlas: str = "") -> dict[str, str]:
    return {"learner/atlas.js": atlas}


def test_atlas_modules_that_keep_nothing_are_clean(make_site: Site):
    site = make_site(files=_atlas_modules("document.title = 'a';"))

    assert site_checks.check_atlas_module_sources(site) == []


def test_a_missing_atlas_module_is_reported(make_site: Site):
    site = make_site(files={"learner/progress.js": ""})

    violations = site_checks.check_atlas_module_sources(site)

    assert [(v.rule, v.detail) for v in violations] == [("atlas-source", "missing")]


@pytest.mark.parametrize(
    "source, kind",
    [
        ("fetch('/state');", "request"),
        ("import('./more.js');", "request"),
        ("const url = 'https://example.org/x';", "other origin"),
        ("localStorage.setItem('a', 'b');", "browser storage"),
        ("sessionStorage.setItem('a', 'b');", "browser storage"),
        ("document.cookie = 'a=b';", "browser storage"),
    ],
)
def test_an_atlas_module_that_reaches_out_or_keeps_data_is_reported(
    make_site: Site, source: str, kind: str
):
    site = make_site(files=_atlas_modules(atlas=source))

    violations = site_checks.check_atlas_module_sources(site)

    assert [v.rule for v in violations] == ["atlas-source"]
    assert violations[0].detail.startswith(kind)


_CONTROL = '<button id="go" type="button">Go</button><script src="control.js"></script>'


def _operated(make_site: Site, browser: Browser, action: str) -> list[Violation]:
    script = (
        f"document.getElementById('go').addEventListener('click', () => {{{action}}});"
    )
    site = make_site(body=_CONTROL, files={"control.js": script})

    def operate(page) -> int:
        page.click("#go")
        return 1

    with served(site) as server:
        return site_checks.check_controls_keep_nothing(
            browser, server, "index.html", operate
        )


def test_a_control_that_keeps_nothing_passes(make_site: Site, browser: Browser):
    assert _operated(make_site, browser, "document.title = 'x';") == []


@pytest.mark.parametrize(
    "action, rule",
    [
        ("fetch('other.html');", "controls-request"),
        ("localStorage.setItem('a', 'b');", "controls-storage"),
        (
            "sessionStorage.setItem('a', 'b'); sessionStorage.clear();",
            "controls-storage",
        ),
        ("document.cookie = 'a=b';", "controls-cookie"),
    ],
)
def test_a_control_that_requests_or_stores_is_reported(
    make_site: Site, browser: Browser, action: str, rule: str
):
    assert rule in rules(_operated(make_site, browser, action))


# A lazy image far below the control: scrolling to it loads it.
_LAZY_IMAGE = (
    '<div style="height: 5000px"></div>'
    '<img id="far" src="pixel.png" alt="A single pixel" width="1" height="1"'
    ' loading="lazy">'
)


@pytest.mark.parametrize(
    "action, found",
    [
        ("document.getElementById('far').scrollIntoView();", set()),
        (
            "document.getElementById('far').scrollIntoView(); fetch('other.html');",
            {"controls-request"},
        ),
    ],
)
def test_a_lazy_image_the_page_loads_is_no_request_of_a_control(
    make_site: Site, browser: Browser, action: str, found: set[str]
):
    script = (
        f"document.getElementById('go').addEventListener('click', () => {{{action}}});"
    )
    site = make_site(body=_CONTROL + _LAZY_IMAGE, files={"control.js": script})

    def operate(page) -> int:
        page.click("#go")
        page.wait_for_timeout(200)
        return 1

    with served(site) as server:
        violations = site_checks.check_controls_keep_nothing(
            browser, server, "index.html", operate
        )
    assert rules(violations) == found


def test_a_check_that_operated_no_control_is_reported(
    make_site: Site, browser: Browser
):
    site = make_site()
    with served(site) as server:
        violations = site_checks.check_controls_keep_nothing(
            browser, server, "index.html", lambda page: 0
        )
    assert rules(violations) == {"controls"}


# --- The caption of a declared figure (Issue #524) ----------------------------


def _declared_png() -> bytes:
    def draw():
        fig, ax = plt.subplots(figsize=(1, 1))
        ax.plot([0, 1], [0, 1])
        return fig

    provenance = figure_provenance.FigureProvenance(
        status="processed",
        dataset="tess-exoplanet-light-curves",
        combines=("simulated",),
        processing="Folded and fitted by this lesson's code.",
    )
    card = figure_provenance.card_of(provenance.dataset)
    return encode(
        draw, metadata=figure_provenance.metadata(provenance, card, "m:fig-x")
    )


def declared_figure(caption_end: str, combines: str = "", status="processed") -> str:
    return (
        '<figure><img src="fig.png" alt="A figure" width="1" height="1">'
        f'<figcaption><span class="figure-status" data-status="{status}"'
        f' data-dataset="tess-exoplanet-light-curves">{status}</span>{combines}'
        f" A figure.{caption_end}</figcaption></figure>"
    )


def _completed_caption() -> tuple[str, str]:
    card = figure_provenance.card_of("tess-exoplanet-light-curves")
    record = figure_provenance.read_metadata(_declared_png())
    return figure_provenance.caption_html(record, card)


def test_a_declared_figure_with_its_completed_caption_passes(make_site: Site):
    after, end = _completed_caption()
    site = make_site(body=declared_figure(end, after))
    (site / "fig.png").write_bytes(_declared_png())

    assert site_checks.check_figure_credits(site) == []


@pytest.mark.parametrize(
    ("part", "text"),
    [
        ("credit", "short credit once"),
        ("details", "full provenance"),
        ("combines", "combined"),
        ("status", "status is not the PNG's"),
        ("painted", "does not name the painted line"),
    ],
)
def test_a_declared_figure_whose_caption_misses_a_part_is_reported(
    make_site: Site, part: str, text: str
):
    after, end = _completed_caption()
    if part == "credit":
        end = end.replace('class="figure-credit"', 'class="other"')
    if part == "details":
        end = end[: end.index("<details")]
    if part == "combines":
        after = ""
    if part == "painted":
        painted = figure_provenance.read_metadata(_declared_png())["pbc:visible-credit"]
        assert painted.startswith(figure_provenance.VISUALIZATION_PREFIX)
        dd = f"<dd>{painted}</dd>"
        assert dd in end
        end = end.replace("<dt>On the image</dt>", "").replace(dd, "")
    site = make_site(
        body=declared_figure(
            end, after, "calibrated" if part == "status" else "processed"
        )
    )
    (site / "fig.png").write_bytes(_declared_png())

    violations = site_checks.check_figure_credits(site)

    assert rules(violations) == {"figure-credit"}
    assert text in site_checks.describe(violations)


def test_a_png_without_the_cards_painted_line_is_reported(make_site: Site):
    def draw():
        fig, ax = plt.subplots(figsize=(1, 1))
        ax.plot([0, 1], [0, 1])
        return fig

    provenance = figure_provenance.FigureProvenance(
        status="processed",
        dataset="tess-exoplanet-light-curves",
        combines=("simulated",),
        processing="Folded and fitted by this lesson's code.",
    )
    card = figure_provenance.card_of(provenance.dataset)
    png = encode(
        draw,
        metadata=figure_provenance.metadata(
            provenance, card, "m:fig-x", visualization=False
        ),
    )
    after, end = figure_provenance.caption_html(
        figure_provenance.read_metadata(png), card
    )
    site = make_site(body=declared_figure(end, after))
    (site / "fig.png").write_bytes(png)

    violations = site_checks.check_figure_credits(site)

    assert rules(violations) == {"figure-credit"}
    assert "painted line is not the card's" in site_checks.describe(violations)


def test_a_credit_without_a_record_in_the_png_is_reported(make_site: Site):
    _, end = _completed_caption()
    site = make_site(body=declared_figure(end).replace("fig.png", "pixel.png"))

    assert rules(site_checks.check_figure_credits(site)) == {"figure-credit"}


@pytest.mark.parametrize(
    ("replaced", "by"),
    [
        (
            'data-dataset="tess-exoplanet-light-curves"',
            'data-dataset="nist-numisheet-dp980"',
        ),
        (
            'data-dataset="tess-exoplanet-light-curves"',
            'data-model-of="tess-exoplanet-light-curves"',
        ),
    ],
)
def test_a_caption_that_names_another_dataset_than_its_png_is_reported(
    make_site: Site, replaced: str, by: str
):
    # Issue #531: the built page's caption names the PNG's dataset, as the
    # cell's fig-dataset, or the card it models, as fig-model-of.
    after, end = _completed_caption()
    site = make_site(body=declared_figure(end, after).replace(replaced, by))
    (site / "fig.png").write_bytes(_declared_png())

    violations = site_checks.check_figure_credits(site)

    assert rules(violations) == {"figure-credit"}
    assert "is not the PNG's" in site_checks.describe(violations)


@pytest.mark.parametrize(
    ("body", "reported"),
    [
        ("<p>The drift is 3e+05 times larger.</p>", "e-notation"),
        ("<p>below <strong>1e-12</strong>.</p>", "e-notation"),
        ("<p>a frequency of 9.6\\xa0rad/s</p>", "escaped character"),
        ("<p>its smallest -0.00: it is positive</p>", "negative zero"),
        ("<p>every error by 4.00 to 4.00, the factor</p>", "equal ends"),
        (
            "<p>The drift is 3\u00a0\u00d7\u00a010⁵ larger, 0.28 to 0.34.</p>",
            None,
        ),
        ("<p>from 4.0 to 4.05, from -5 to 5, and -0.007</p>", None),
        ("<p><code>tolerance = 1e-12</code></p>", None),
        ("<table><tr><td>1e-12</td><td>-0.00</td></tr></table>", None),
        ('<div class="cell-output"><div>measured 7e-15</div></div>', None),
        (
            '<p><span class="claim" data-type="observational">Observational'
            " (tolerance 1e-12)</span>: it holds.</p>",
            None,
        ),
    ],
)
def test_a_number_that_reads_as_program_output_is_reported(
    make_site: Site, body: str, reported: str | None
):
    violations = site_checks.check_prose_numbers(make_site(body=body))
    if reported is None:
        assert violations == []
    else:
        assert [reported in v.detail for v in violations] == [True]
