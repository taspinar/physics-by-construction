"""The data card a measured-data lab shows on its page, read from the card."""

import html
import re
from pathlib import Path

import pytest

from pbc.authoring import data_card
from pbc.authoring.datalab import LICENCE_WORDS, data_card_markup, figures_of
from pbc.authoring.repository import REPOSITORY_ROOT
from pbc.data import REGISTRY_DIR
from pbc.data.card import load_cards

CARDS = load_cards(REGISTRY_DIR)
GO = [name for name, card in CARDS.items() if card["decision"]["value"] == "go"]


@pytest.mark.parametrize("dataset", GO)
def test_the_card_of_each_go_dataset_shows_what_a_reader_needs(dataset):
    card = CARDS[dataset]
    markup = data_card(dataset).markup
    assert f'data-dataset="{dataset}"' in markup
    licence = card["rights"]["licence"]
    assert LICENCE_WORDS.get(licence, licence) in markup
    assert f"./scripts/fetch-data.sh {dataset}" in markup
    assert "No-LLM path" in markup
    assert f"data/samples/{dataset}/" in markup
    for artifact in card["artifacts"]:
        assert artifact["type"] in markup
    assert "<caption>" in markup and 'scope="col"' in markup


def test_the_card_names_the_figure_status_of_every_artifact_type():
    markup = data_card("aalborg-submerged-bar").markup
    assert "<td>processed-measured</td><td>processed</td>" in markup
    assert "<td>modelled-reference</td><td>simulated</td>" in markup


def test_the_card_escapes_the_text_of_the_dataset_card():
    card = dict(CARDS["npl-onwafer-sparameters"], title="A <b>bold</b> & title")
    markup = data_card_markup(card)
    assert (
        "<b>bold</b>" not in markup and "&lt;b&gt;bold&lt;/b&gt; &amp; title" in markup
    )


def test_a_dataset_without_a_go_decision_has_no_card_on_a_page():
    survey = next(n for n, c in CARDS.items() if c["decision"]["value"] != "go")
    with pytest.raises(ValueError, match="needs a go"):
        data_card(survey)


# The datasets a lesson shows a card of (Issue #707, Part C).
SHOWN = sorted(
    {
        name
        for page in (REPOSITORY_ROOT / "site" / "lessons").glob("*/*/index.qmd")
        for name in re.findall(r'data_card\(\s*"([a-z0-9-]+)"', page.read_text("utf-8"))
    }
)
# Words of the project's own process that a reader of a card does not know.
DEVELOPER_WORDS = re.compile(
    r"\b(spike|dossier|supervisor|F\d{2,3}|Issue #\d+|plan \d+)\b"
)


def _visible_text(markup: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", " ", markup))


def test_lessons_show_cards():
    assert len(SHOWN) >= 20


@pytest.mark.parametrize("dataset", SHOWN)
def test_a_card_is_closed_and_states_no_result_of_its_lab(dataset):
    """The card does not stand open before the first observation, and the
    estimates made from the data stay in the dataset's notes, which it links."""
    markup = data_card(dataset).markup
    assert markup.startswith('<details class="data-card-details">')
    assert "<details open" not in markup
    text = _visible_text(markup)
    assert "Derived" not in text
    if "Derived (dossier):" in " ".join(str(CARDS[dataset]["uncertainty"]).split()):
        assert "the lab derives its own" in text


@pytest.mark.parametrize("dataset", SHOWN)
def test_a_card_has_no_developer_wording(dataset):
    """The attribution is left out: it is the citation as the rights holder
    or the owner published it, a registration (the plan of #707)."""
    card = dict(CARDS[dataset])
    card["rights"] = dict(card["rights"], attribution="")
    text = _visible_text(data_card_markup(card))
    assert DEVELOPER_WORDS.findall(text) == []
    assert "equivalent-permission" not in text


def test_the_card_names_only_the_figures_made_from_its_dataset(tmp_path: Path):
    page = tmp_path / "index.qmd"
    page.write_text(
        "#| fig-dataset: aalborg-submerged-bar\n#| fig-dataset: [other, x-y]\n",
        encoding="utf-8",
    )
    assert figures_of("aalborg-submerged-bar", page) == 1
    assert figures_of("other", page) == 1
    assert figures_of("ad3-rlc-pilot", page) == 0
    card = CARDS["aalborg-submerged-bar"]
    assert "the figures of this page that name this dataset" in data_card_markup(
        card, 1
    )
    assert "no figure of this page is drawn from this dataset" in data_card_markup(
        card, 0
    )


def test_the_card_counts_figures_on_a_lesson_page_only(monkeypatch):
    """The card reads ``index.qmd`` beside the page. Outside a lesson
    directory that file is another page: from ``site/`` it is the home page,
    and the card of the sample page said that none of its figures is drawn
    from the dataset though one is (review of Issue 707, round 2, MIN1)."""
    dataset = "npl-onwafer-sparameters"
    sample = (REPOSITORY_ROOT / "site/rendering-check.qmd").read_text(encoding="utf-8")
    assert f"#| fig-dataset: {dataset}" in sample
    monkeypatch.chdir(REPOSITORY_ROOT / "site")
    markup = data_card(dataset).markup
    assert "figure" not in markup.split("data/samples/")[1].split("</p>")[0]
    assert "no figure of this page is drawn from this dataset" not in markup

    lesson = next(
        page.parent
        for page in sorted((REPOSITORY_ROOT / "site/lessons").glob("*/*/index.qmd"))
        if "fig-dataset: aalborg-submerged-bar" in page.read_text(encoding="utf-8")
    )
    monkeypatch.chdir(lesson)
    assert (
        "the figures of this page that name this dataset"
        in data_card("aalborg-submerged-bar").markup
    )


def test_the_card_is_the_same_in_a_copy_of_the_site(tmp_path: Path, monkeypatch):
    """The determinism check builds the site a second time from a copy of the
    sources in another directory: the card must find its lesson page from
    the website project around it, not from the repository's path."""
    import shutil

    lesson = next(
        page.parent
        for page in sorted((REPOSITORY_ROOT / "site/lessons").glob("*/*/index.qmd"))
        if "fig-dataset: aalborg-submerged-bar" in page.read_text(encoding="utf-8")
    )
    monkeypatch.chdir(lesson)
    here = data_card("aalborg-submerged-bar").markup
    copy = tmp_path / "site" / lesson.relative_to(REPOSITORY_ROOT / "site")
    copy.mkdir(parents=True)
    shutil.copy(lesson / "index.qmd", copy / "index.qmd")
    shutil.copy(REPOSITORY_ROOT / "site/_quarto.yml", tmp_path / "site/_quarto.yml")
    monkeypatch.chdir(copy)
    assert data_card("aalborg-submerged-bar").markup == here
