"""The post-render script of the reading layout (site/reading.py, Issue #720)
and the script that closes the outcomes on a phone: the second contents list,
the disclosure around the outcomes, and the span that keeps an inline equation
and its punctuation together (Issue #730). What a reader sees is tested on the
built site (tests/e2e/test_reading_layout.py)."""

import importlib.util
import re

import pytest
from support.paths import SITE_SOURCE

SCRIPT = SITE_SOURCE / "learner" / "outcomes.js"
STYLE = (SITE_SOURCE / "assets" / "site.css").read_text(encoding="utf-8")
CODE = "\n".join(
    line
    for line in SCRIPT.read_text(encoding="utf-8").splitlines()
    if not line.lstrip().startswith("//")
)

TOC = """<nav id="TOC" role="doc-toc" aria-labelledby="toc-title" class="toc-active">
<h2 id="toc-title">On this page</h2>
<ul>
<li><a href="#one" id="toc-one" class="nav-link active">One</a>
<ul class="collapse">
<li><a href="#inner" id="toc-inner" class="nav-link">Inner</a>
<ul class="collapse"><li><a href="#deep" id="toc-deep">Deep</a></li></ul></li>
</ul></li>
<li><a href="#two" id="toc-two" class="nav-link">The <em>second</em></a></li>
</ul>
</nav>
"""
TITLE = '<header id="title-block-header" class="x"><h1>T</h1></header>\n'
OUTCOMES = "<ul>\n<li>Do one thing</li>\n<li>Do another</li>\n</ul>"
HEADER = f"""<div class="lesson-header">
<dl>
<dt>Course</dt>
<dd>
Mechanics
</dd>
<dt>What you\u2019ll learn</dt>
<dd>
{OUTCOMES}
</dd>
<dt>Next</dt>
<dd>
None
</dd>
</dl>
<details class="lesson-header-details">
<summary>More</summary>
</details>
</div>
"""
CELL = '<div class="cell">\n'
LESSON = f"{TOC}<main>\n{TITLE}{CELL}{HEADER}</div></main>"


def _reading():
    spec = importlib.util.spec_from_file_location("reading", SITE_SOURCE / "reading.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


reading = _reading()


def test_the_phone_contents_list_the_top_sections_closed_without_a_second_id():
    page = reading.with_contents(LESSON)
    (box,) = re.findall(r'<nav class="contents-phone".*?</nav>', page, re.S)

    assert re.findall(r'<a href="([^"]+)">(.*?)</a>', box) == [
        ("#one", "One"),
        ("#two", "The <em>second</em>"),
    ]
    assert "<details><summary>On this page</summary>" in box  # closed
    assert 'role="doc-toc"' in box
    assert "id=" not in box
    # The page is otherwise what it was.
    assert page.replace(box + "\n", "") == LESSON


@pytest.mark.parametrize(
    ("after_title", "follows"),
    [
        (CELL + HEADER, '<div class="lesson-header">'),
        (
            CELL + '<p class="capstone-kind">Kind</p>\n'
            '<div class="lesson-header lesson-header-capstone">',
            '<div class="lesson-header lesson-header-capstone">',
        ),
        ('<nav class="pbc-breadcrumb">B</nav>\n<p>Text</p>', "<p>Text</p>"),
        ("<p>Text</p>", "<p>Text</p>"),
    ],
    ids=["lesson", "capstone", "introduction", "supporting page"],
)
def test_the_phone_contents_come_after_the_title(after_title: str, follows: str):
    page = reading.with_contents(f"{TOC}<main>{TITLE}{after_title}</main>")
    before, after = re.split(r'<nav class="contents-phone".*?</nav>', page, flags=re.S)
    assert "</h1>" in before
    assert after.lstrip().startswith(follows)


def test_a_page_without_contents_or_title_is_left_alone():
    for page in ("<main><p>x</p></main>", f"{TOC}<main></main>", f"<main>{TITLE}"):
        assert reading.with_contents(page) == page


def test_the_outcomes_are_in_a_disclosure_open_in_the_html():
    page = reading.with_outcomes(LESSON, depth=3)

    assert '<details class="lesson-outcomes" open>' in page
    assert OUTCOMES + "</details>" in page
    # The control's label is text of the page, which its name contains.
    assert (
        '<summary aria-label="What you\'ll learn: 2 outcomes">'
        '<span class="lesson-outcomes-label">2 outcomes</span></summary>' in page
    )
    assert '</details><script src="../../../learner/outcomes.js"></script>' in page
    assert reading.with_outcomes(TOC, depth=0) == TOC


@pytest.mark.parametrize(
    ("after", "kept"),
    [
        (", and", ","),
        (") of the", ")"),
        ("), so", "),"),
        (".”", ".”"),
        ("&#39;s law", "&#39;"),
        ("-body", "-"),
        ("&comma; and", "&comma;"),
        ("&#44; and", "&#44;"),
        ("&#x2C; and", "&#x2C;"),
        ("&hellip;&rdquo; and", "&hellip;&rdquo;"),
    ],
)
def test_an_inline_equation_keeps_the_punctuation_directly_after_it(
    after: str, kept: str
):
    math = '<math display="inline"><mi>x</mi></math>'
    page = reading.with_math_tails(f"<p>{math}{after}</p>")
    assert page == (
        f'<p><span class="math-tail">{math}{kept}</span>{after[len(kept) :]}</p>'
    )


@pytest.mark.parametrize(
    "page",
    [
        '<p><math display="inline"><mi>x</mi></math> and (so)</p>',
        '<p><math display="inline"><mi>x</mi></math>&lt; 1</p>',
        '<p><math display="inline"><mi>x</mi></math>&nbsp;m</p>',
        '<p><math display="inline"><mi>x</mi></math>&amp; y</p>',
        '<p><math display="inline"><mi>x</mi></math>&nosuch; y</p>',
        '<p><math display="block"><mi>x</mi></math>, so</p>',
    ],
    ids=[
        "a space",
        "a relation",
        "an encoded space",
        "an ampersand",
        "no character",
        "a display equation",
    ],
)
def test_other_text_after_an_equation_is_left_alone(page: str):
    assert reading.with_math_tails(page) == page


def test_an_equation_is_joined_whatever_else_the_page_already_joins():
    math = '<math display="inline"><mi>x</mi></math>'
    joined = f'<span class="math-tail">{math},</span>'
    page = f"<p>{math}, {joined} {math}, and {math} so</p><p>({math}, {math})</p>"

    once = reading.with_math_tails(page)

    tail = f'<span class="math-tail">{math})</span>'
    assert once == (
        f"<p>{joined} {joined} {joined} and {math} so</p><p>({joined} {tail}</p>"
    )
    assert reading.with_math_tails(once) == once


MATH = '<math display="inline"><mi>x</mi></math>'


@pytest.mark.parametrize(
    "page",
    [
        "[MATH<em>,</em>] so",
        "[MATH<em>, and <em>so</em> on</em>] so",
        "a [<em>b [MATH]</em>,] so",
        '[<span id="c"><strong>b</strong> <a href="x>y">[MATH]</a></span>).] so',
        "[<em>[MATH]</em><strong>, b</strong>] so",
        "[<em>b [MATH,] c [MATH]</em>,] so",
        "[MATH<em>, b [MATH]</em>,] so",
        "[<em>[MATH,] b [MATH]</em><strong>, c [MATH]</strong>,] so",
        "[MATH<em>, b [MATH.]</em>] so",
        "MATH <em>, b</em> <em>MATH </em>, MATH<em>b</em>, MATH</p><p>, b",
        "MATH</em>, b",
        "<em>a <strong>b MATH</em>, c</strong>, d",
        "<em>a <strong>b</em> MATH</strong>, c",
        "<em>a [<strong>b [MATH]</strong>,] c",
        "<script>'MATH, </span>'</script><!-- MATH, --> [<span>[MATH]</span>,]",
    ],
    ids=[
        "punctuation in an element",
        "an element that goes on",
        "the equation ends an element",
        "nested elements",
        "one element ends and one starts",
        "a joined equation in the element",
        "two that share an element",
        "two that share an element after a joined equation",
        "one inside the other",
        "not directly after it",
        "a tag without its partner",
        "elements that cross",
        "elements that cross before the equation",
        "an element that is never closed around it",
        "scripts and comments",
    ],
)
def test_an_equation_is_joined_to_punctuation_across_inline_tags(page: str):
    """Brackets mark where the span is expected (review 02, M1)."""
    expected = page.replace("[", '<span class="math-tail">').replace("]", "</span>")
    expected = expected.replace("MATH", MATH)
    plain = page.replace("[", "").replace("]", "").replace("MATH", MATH)

    once = reading.with_math_tails(plain)

    assert once == expected
    assert reading.with_math_tails(once) == once


@pytest.mark.parametrize(
    ("part", "nested", "what"),
    [
        ("</ul>\n</nav>", "</ul><nav>x</nav>\n</nav>", "table of contents"),
        ("<h1>T</h1>", "<header>x</header><h1>T</h1>", "title block"),
        ("<li>Do another", "<li>Do <ul><li>x</li></ul>", "list of outcomes"),
        (HEADER, '<nav class="pbc-breadcrumb"><nav>x</nav></nav>', "breadcrumb"),
    ],
    ids=["contents", "title", "outcomes", "breadcrumb"],
)
def test_a_page_of_another_structure_stops_the_render_with_its_name(
    tmp_path, monkeypatch: pytest.MonkeyPatch, part: str, nested: str, what: str
):
    """Never markup in a place that was guessed (review 06, M1)."""
    page = tmp_path / "x" / "index.html"
    page.parent.mkdir()
    source = LESSON.replace(CELL, "").replace(part, nested)
    assert nested in source
    page.write_text(source, encoding="utf-8")
    monkeypatch.setenv("QUARTO_PROJECT_OUTPUT_DIR", str(tmp_path))

    with pytest.raises(SystemExit, match=f"x/index.html: the {what} holds a <"):
        reading.main()

    assert page.read_text(encoding="utf-8") == source


def test_the_script_rewrites_every_built_page_once(
    tmp_path, monkeypatch: pytest.MonkeyPatch
):
    page = tmp_path / "lessons" / "x" / "index.html"
    page.parent.mkdir(parents=True)
    page.write_text(LESSON, encoding="utf-8")
    monkeypatch.setenv("QUARTO_PROJECT_OUTPUT_DIR", str(tmp_path))

    reading.main()
    once = page.read_text(encoding="utf-8")
    assert 'src="../../learner/outcomes.js"' in once
    assert 'class="contents-phone"' in once
    reading.main()
    assert page.read_text(encoding="utf-8") == once


def test_the_browser_script_does_one_thing_at_the_header_s_break_point():
    (query,) = re.findall(r'matchMedia\("([^"]+)"\)', CODE)
    assert query == "(max-width: 575.98px)"
    assert ".lesson-outcomes > summary" in "".join(STYLE.split(f"@media {query}")[1:])
    assert re.findall(r"addEventListener\(\"(\w+)\"", CODE) == ["change"]
    for word in ("fetch", "import", "Storage", "cookie", "http", "innerHTML", "setT"):
        assert word not in CODE, word
