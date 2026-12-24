"""Required checks on the built site (architecture, "Built-site checks").

The site is served under the path of its public address, so everything here
also holds when the site sits in a sub-path of its host.
"""

import html
import json
import re
from pathlib import Path

import pytest
import yaml
from playwright.sync_api import Browser, Page
from support import lesson_checks, site_checks
from support.paths import REPO_ROOT, SITE_SOURCE
from support.site_checks import DESKTOP, describe
from support.site_server import (
    SiteServer,
    configured_base_path,
    configured_site_url,
)

from pbc.authoring import LearningPath, design


def test_navigation_entries_stay_on_a_phone_screen(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_navigation_fits(browser, server, site_dir)
    assert not violations, describe(violations)


def test_images_have_alt_text_and_dimensions(site_dir: Path):
    violations = site_checks.check_images(site_dir)
    assert not violations, describe(violations)


def test_no_file_refers_to_a_resource_on_another_origin(site_dir: Path):
    violations = site_checks.check_static_origins(
        site_dir, configured_site_url(SITE_SOURCE)
    )
    assert not violations, describe(violations)


def test_internal_links_resolve_under_the_sub_path(site_dir: Path):
    violations = site_checks.check_internal_links(
        site_dir, configured_base_path(SITE_SOURCE), configured_site_url(SITE_SOURCE)
    )
    assert not violations, describe(violations)


def test_no_number_of_the_prose_reads_as_program_output(site_dir: Path):
    violations = site_checks.check_prose_numbers(site_dir)
    assert not violations, describe(violations)


def test_pages_request_nothing_from_another_origin_and_set_no_cookie(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_requests_and_cookies(browser, server, site_dir)
    assert not violations, describe(violations)


def test_pages_are_readable_without_javascript(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_readable_without_javascript(
        browser, server, site_dir
    )
    assert not violations, describe(violations)


def test_pages_and_figures_fit_phone_tablet_and_desktop_width(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_no_horizontal_scroll(browser, server, site_dir)
    assert not violations, describe(violations)


def test_wcag_scan_finds_no_violation(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_accessibility(browser, server, site_dir)
    assert not violations, describe(violations)


def test_skip_link_and_navigation_focus_pass_the_keyboard_pass(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_keyboard_navigation(browser, server, site_dir)
    assert not violations, describe(violations)


def test_every_page_loads_within_the_payload_budget(
    browser: Browser, server: SiteServer, site_dir: Path, capsys: pytest.CaptureFixture
):
    sizes = site_checks.measure_payloads(browser, server, site_dir)
    with capsys.disabled():
        print("\nInitial payload by page (bytes):")
        for name, size in sorted(sizes.items()):
            print(f"  {size:>10,}  {name}")
    violations = site_checks.check_payload(sizes)
    assert not violations, describe(violations)


def test_the_site_is_served_from_a_sub_path(server: SiteServer):
    # Guards the tests above: at the root of a host they could not detect a
    # link that breaks on GitHub Pages.
    assert server.base_path not in ("", "/")


@pytest.fixture
def page(browser: Browser) -> Page:
    context = browser.new_context(viewport=DESKTOP)
    yield context.new_page()
    context.close()


_MATH_FONT_LOADED = """
async () => {
  await document.fonts.ready;
  return [...document.fonts].some(
    (font) => font.family.replaceAll('"', "") === "STIX Two Math"
      && font.status === "loaded"
  );
}
"""


# A page with display equations. The home page had one until F124 replaced its
# section "One result, constructed and proved"; the first lesson has several.
EQUATION_PAGE = "lessons/mechanics/01-kinematics-as-a-program/index.html"


def test_a_page_renders_an_equation_as_mathml_in_the_site_font(
    page: Page, server: SiteServer
):
    page.goto(server.url + EQUATION_PAGE, wait_until="load")

    equation = page.locator('math[display="block"]').first
    box = equation.bounding_box()
    assert box is not None and box["width"] > 0 and box["height"] > 0
    assert page.evaluate(_MATH_FONT_LOADED), "the self-hosted math font did not load"
    # MathML is the rendering, not a fallback next to a script renderer.
    assert page.locator(".MathJax, .katex, mjx-container").count() == 0


def test_home_page_links_to_the_repository(page: Page, server: SiteServer):
    repository = yaml.safe_load((SITE_SOURCE / "_quarto.yml").read_text())["website"][
        "repo-url"
    ]
    page.goto(server.url + "index.html", wait_until="load")

    assert page.locator(f'main a[href="{repository}"]').count() >= 1


def test_every_page_states_both_licences_in_the_footer(
    page: Page, server: SiteServer, site_dir: Path
):
    for built in site_checks.html_pages(site_dir):
        page.goto(server.url + built.relative_to(site_dir).as_posix())
        footer = page.locator("footer").inner_text()
        assert "MIT" in footer and "CC BY 4.0" in footer, built.name


def test_the_built_header_has_four_items_and_the_footer_the_secondary_pages(
    page: Page, server: SiteServer
):
    """No link of the navigation and the footer appears twice; the mark's
    link to the home page is the brand, not an item."""
    first = LearningPath.read(SITE_SOURCE).lessons[0].page.removesuffix(".qmd")
    for name in ("index.html", "about.html", f"{first}.html"):
        page.goto(server.url + name, wait_until="load")
        items = page.locator(".navbar .navbar-nav .nav-link")
        assert [text.strip() for text in items.all_inner_texts()] == [
            "Home",
            "Course Atlas",
            "About",
            "Start learning",
        ], name
        assert page.locator(".navbar .navbar-nav .nav-link .pbc-start").count() == 1
        secondary = page.locator("footer .footer-items .nav-link")
        assert [text.strip() for text in secondary.all_inner_texts()] == [
            "Run the code",
            "Glossary",
            "Scientific evidence",
            "For educators",
            "Contribute",
            "Source",
        ], name
        links = hrefs(page.locator(".navbar .navbar-nav a, footer a"))
        assert len(links) == len(set(links)), name
        for link in links:
            if link.startswith(server.url):
                assert page.request.get(link).ok, link


def hrefs(locator) -> list[str]:
    return locator.evaluate_all("links => links.map(a => a.href.split('#')[0])")


def test_rendering_check_page_shows_each_display_form_of_code_labelled(
    page: Page, server: SiteServer
):
    """ADR 023 decisions 3 and 4 in the compact display of Issue #536: the
    generated header is one line with the short label "Shortened function";
    an omission is "(...)" on the screen and the lines in words for a screen
    reader; a selection is labelled for a screen reader and ends with the
    link to the full function; a part of a selection offers no copy of
    itself."""
    page.goto(server.url + "rendering-check.html", wait_until="load")
    main = page.locator("main")

    # Both selections of offset_crossing, whose source writes its header
    # one parameter per line, show it generated on one line (review M1).
    headers = main.locator("[data-signature] code").all_text_contents()
    assert len(headers) == 2
    for header in headers:
        assert header.startswith("def offset_crossing(strain, stress,")
        assert len(header.strip().splitlines()) == 1
    assert "    strain: ArrayLike," not in main.inner_text()
    # The only visible labels are the short ones beside the generated headers.
    labels = main.locator(".excerpt-label").all_inner_texts()
    assert len(labels) == 2
    assert all(label.startswith("Shortened function") for label in labels)
    assert "Generated signature of" not in main.inner_text()
    hidden = main.locator(".excerpt-selection > p > .visually-hidden")
    assert any(
        t.startswith("Selected lines of offset_crossing")
        for t in hidden.all_text_contents()
    )
    marks = main.locator(".excerpt-omission .omission-mark").all_text_contents()
    assert marks and all(mark == "(...)" for mark in marks)
    texts = main.locator(".excerpt-omission .visually-hidden").all_text_contents()
    assert any(
        re.fullmatch(r"The docstring, lines \d+ to \d+, is not shown\.", t)
        for t in texts
    )
    assert any(re.fullmatch(r"Lines \d+ to \d+ are not shown\.", t) for t in texts)
    for selection in main.locator(".excerpt:has(.excerpt-selection)").all():
        link = selection.locator(".excerpt-source a.source-link")
        assert link.inner_text().startswith("Full function on GitHub")
    # One frame per selection: the generated header at its top, one scroll
    # area that the keyboard reaches, and the link under the frame.
    assert main.locator(".excerpt-frame [data-signature]").count() == 2
    for frame in main.locator(".excerpt-frame").all():
        assert frame.locator(".excerpt-selection[tabindex='0']").count() == 1
        inside = ".excerpt-selection [tabindex='0'], .excerpt-source"
        assert frame.locator(inside).count() == 0
    # The highlighting of a selection is the build's, like a plain listing's.
    assert main.locator(".excerpt-part code span.op").count() > 0
    assert main.locator(".excerpt-selection .code-copy-button").count() == 0
    for signature in main.locator("[data-signature]").all():
        assert signature.locator("xpath=..").locator(".code-copy-button").count() == 0
    figure_source = main.locator(".figure-source a.source-link")
    assert figure_source.inner_text().startswith("Figure source")


def test_rendering_check_page_shows_code_output_figure_and_equations(
    page: Page, server: SiteServer
):
    page.goto(server.url + "rendering-check.html", wait_until="load")

    # Code is highlighted at build time: tokens carry classes with a colour.
    assert page.locator("pre.sourceCode code span[class]").count() > 0
    # The output is what the executed cell printed.
    assert "x = +1.0000 m" in page.locator(".cell-output-stdout").first.inner_text()
    # The figure was produced by the build and loads.
    for image in page.locator("img.figure-img").all():
        assert image.evaluate("image => image.complete && image.naturalWidth > 0")
    # Every equation has a rendered box.
    boxes = page.locator("math").evaluate_all(
        "equations => equations.map(e => e.getBoundingClientRect().width)"
    )
    assert len(boxes) >= 4 and all(width > 0 for width in boxes)


def test_the_built_site_makes_no_request_to_an_llm_provider(site_dir: Path):
    """The site never calls an LLM (architecture, invariant I2)."""
    hosts = ("api.openai.com", "api.anthropic.com", "generativelanguage.googleapis")
    offenders = [
        path.relative_to(site_dir).as_posix()
        for path in site_dir.rglob("*")
        if path.suffix in {".html", ".js", ".css", ".json"}
        and any(host in path.read_text(errors="ignore") for host in hosts)
    ]
    assert not offenders, f"these files refer to an LLM provider: {offenders}"


def test_sample_page_renders_every_design_component_with_its_colours(
    browser: Browser, server: SiteServer
):
    """Runs in the engine chosen with --engine, so that the sample page can be
    checked in Chromium, Firefox, and WebKit."""
    context = browser.new_context(viewport=DESKTOP)
    page = context.new_page()
    page.goto(server.url + "rendering-check.html", wait_until="load")

    for selector in (
        ".learn-box",
        ".assumptions",
        "div.claim",
        ".table-scroll table.result-table",
        ".annotated-excerpt ol",
        ".go-deeper",
        ".exercise.self-check",
        "details.hint",
        ".path-rows .path-card",
        ".prerequisite-graph",
        ".footer-attribution",
        "figcaption .figure-status",
    ):
        # A component may also stand inside a closed disclosure (the table of
        # the data card, Issue #707); the page must show it visibly somewhere.
        shown = page.locator(selector).filter(visible=True)
        assert shown.count() > 0 and shown.first.is_visible(), selector

    def colours(selector: str) -> tuple[str, str]:
        return tuple(
            page.locator(selector).first.evaluate(
                f"e => getComputedStyle(e).{property}"
            )
            for property in ("color", "backgroundColor")
        )

    def rgb(colour: str) -> str:
        red, green, blue = (int(colour[i : i + 2], 16) for i in (1, 3, 5))
        return f"rgb({red}, {green}, {blue})"

    for kind, selector, labels in (
        ("claim", "span.claim[data-type='{}']", design.CLAIM_LABELS),
        ("status", ".figure-status[data-status='{}']", design.STATUS_LABELS),
    ):
        for name, label in labels.items():
            assert colours(selector.format(name)) == (
                rgb(label.foreground),
                rgb(label.background),
            ), f"{kind} {name}"
    context.close()


def test_a_wide_table_keeps_its_caption_readable_on_a_phone(
    browser: Browser, server: SiteServer
):
    """A result table wider than a phone scrolls inside its box, and its
    caption reads whole within the box, before and after the table is
    scrolled to its end (F127, part 2; the F160 finding C8)."""
    context = browser.new_context(viewport=site_checks.PHONE)
    page = context.new_page()
    page.goto(server.url + "rendering-check.html", wait_until="load")
    boxes = page.locator(".table-scroll").filter(
        has=page.locator("table.result-table > caption")
    )
    wide = [
        box
        for box in boxes.all()
        if box.evaluate("e => e.scrollWidth > e.clientWidth + 1")
    ]
    assert wide, "the sample page has no result table wider than a phone"

    def caption_inside(box) -> bool:
        return box.evaluate(
            """e => {
                const b = e.getBoundingClientRect();
                const c = e.querySelector('caption').getBoundingClientRect();
                return c.width > 0 && c.left >= b.left - 1 && c.right <= b.right + 1;
            }"""
        )

    for box in wide:
        assert caption_inside(box), "the caption is cut at the start"
        box.evaluate("e => { e.scrollLeft = e.scrollWidth; }")
        assert caption_inside(box), "the caption scrolls away with the table"
    context.close()


def test_search_finds_a_lesson_by_a_term_in_its_body(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_search_finds_a_lesson(
        browser,
        server,
        site_dir,
        "index.html",
        "eccentricity",
        "lessons/mechanics/08-kepler-orbit/index.html",
    )
    assert not violations, describe(violations)


def test_search_control_is_replaced_by_the_learning_path_without_javascript(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_search_falls_back_without_javascript(
        browser, server, site_dir, "path/index.html"
    )
    assert not violations, describe(violations)


def test_the_search_index_is_part_of_the_site_and_within_the_payload_budget(
    site_dir: Path,
):
    # A page fetches the index when it is searched, on top of what it loads.
    violations = site_checks.check_search_index(site_dir)
    assert not violations, describe(violations)


def test_the_search_index_holds_the_prose_of_a_page_and_not_its_code(
    site_dir: Path,
):
    """site/search-index.py removes code and printed output from the index:
    a reader searches for a concept, and the code would use up the budget."""
    entries = json.loads((site_dir / "search.json").read_text(encoding="utf-8"))
    assert entries, "the search index is empty"
    assert all(entry["text"].strip() for entry in entries)
    pre = re.compile(r"<pre\b[^>]*>(.*?)</pre>", re.DOTALL)
    indexed_code = []
    for entry in entries:
        page = entry["href"].split("#")[0]
        text = "".join(entry["text"].split())
        for block in pre.findall((site_dir / page).read_text(encoding="utf-8")):
            code = "".join(html.unescape(re.sub(r"<[^>]+>", "", block)).split())
            # A short block, such as one command, can also stand in the prose.
            if len(code) >= 80 and code in text:
                indexed_code.append(f"{entry['href']}: {code[:60]}")
    assert not indexed_code, "\n".join(indexed_code[:10])


def test_a_figure_made_from_a_dataset_carries_a_status_its_card_allows(
    site_dir: Path,
):
    """A figure of a measured sample is measured, calibrated, or processed,
    never simulated (ADR 007)."""
    violations = site_checks.check_figure_datasets(site_dir)
    assert not violations, describe(violations)


def test_a_declared_figure_states_its_status_and_credit_at_the_caption(
    site_dir: Path,
):
    """Every figure whose experiment declares its provenance (Issues #524,
    #531) carries its record, and its caption states it from the card;
    exactly the lessons with such a figure show a credit at a caption."""
    violations = site_checks.check_figure_credits(site_dir)
    assert not violations, describe(violations)
    credited = {
        page.relative_to(site_dir).as_posix()
        for page in site_checks.html_pages(site_dir)
        if 'class="figure-credit"' in page.read_text(encoding="utf-8")
    }
    expected = {
        page.relative_to(SITE_SOURCE).with_suffix(".html").as_posix()
        for page in lesson_checks.declared_figure_pages(REPO_ROOT)
    }
    assert expected, "no lesson declares the provenance of a figure"
    assert credited == expected, (
        f"credited without a declaration: {sorted(credited - expected)};"
        f" declared without a credit: {sorted(expected - credited)}"
    )


def test_the_measured_data_pattern_shows_the_card_the_labels_and_the_no_llm_path(
    page: Page, server: SiteServer
):
    page.goto(server.url + "rendering-check.html", wait_until="load")
    # The card is a closed disclosure (Issue #707): open it to read it.
    card = page.locator(".data-card")
    assert not card.is_visible()
    page.locator(".data-card-details > summary").first.click()
    assert card.is_visible()
    text = card.inner_text()
    for part in ("CC BY 4.0", "calibrated-observation", "calibrated", "fetch-data.sh"):
        assert part in text, part
    assert "No-LLM path" in text
    figure = page.locator("figcaption .figure-status[data-dataset]").first
    assert figure.get_attribute("data-status") in (
        "measured",
        "calibrated",
        "processed",
    )
    model = page.locator("figcaption .figure-status[data-model-of]").first
    assert model.get_attribute("data-status") == "simulated"
    assert model.get_attribute("data-dataset") is None


def test_every_lesson_has_one_verified_preview_within_the_budget(
    browser: Browser, server: SiteServer, site_dir: Path
):
    violations = site_checks.check_previews(
        site_dir,
        LearningPath.read(SITE_SOURCE),
        SITE_SOURCE,
        configured_site_url(SITE_SOURCE),
    )
    sizes = site_checks.measure_payloads(browser, server, site_dir)
    violations += site_checks.check_path_payload_with_previews(sizes, site_dir)
    assert not violations, describe(violations)
