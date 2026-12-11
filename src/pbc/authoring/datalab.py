"""The data card of a measured-data lab, rendered on the page (ADR 007).

A lab page calls ``data_card`` from a cell with ``#| echo: false``. The card
shows what a reader needs to judge the data: the source and its version, the
licence and the attribution text, the type of every artifact and the figure
status it gives, where the committed sample is or how to download the full
data, and the path that works without any model. It is read from
``data/registry`` when the page is built, so the page cannot drift from it.

The card is a closed native disclosure, so that it does not stand open before
the lab's first observation, and it never states a result of the lab before
the lab derives it (Issue #707): the estimates the registry records after
"Derived (dossier):" stay in the dataset's notes, which the card links.
"""

import re
from dataclasses import dataclass
from html import escape
from pathlib import Path

from pbc.authoring.repository import repository_url
from pbc.authoring.tables import table_markup
from pbc.authoring.website import PAGE_FILE, project_root
from pbc.authoring.widgets import _raw_html
from pbc.data import REGISTRY_DIR, SAMPLES_DIR
from pbc.data.card import load_card
from pbc.data.status import STATUS_OF_ARTIFACT

NO_LLM_PATH = (
    "Everything on this page, the figures included, is reproduced from the "
    "files named here by the code of the page, with no language model and no "
    "account. An agent may help you explore the data; what it says is never data."
)


# The licence values of ADR 007 that are not a licence's own name, in the
# words a reader understands (the registry keeps the value).
LICENCE_WORDS = {
    "equivalent-permission": (
        "Written permission of the rights holder, equivalent to an open"
        " licence for this use"
    ),
}
# Where a field of the registry turns from the record's own statement to the
# estimates made from the data when the dataset was accepted.
_DERIVED = re.compile(r"\s*Derived \(dossier\):.*\Z", re.DOTALL)


def _record_statement(text: str) -> tuple[str, bool]:
    """The record's own statement of a field, and whether estimates made from
    the data were left out."""
    joined = " ".join(str(text).split())
    shown = _DERIVED.sub("", joined)
    return shown, shown != joined


def figures_of(dataset: str, page: Path) -> int:
    """How many figures of the lesson ``page`` declare that they are made from
    ``dataset`` (``#| fig-dataset:``)."""
    declared = re.findall(
        r"^#\|\s*fig-dataset:\s*(.+)$", page.read_text(encoding="utf-8"), re.MULTILINE
    )
    return sum(dataset in re.split(r"[\s,\[\]]+", line) for line in declared)


def _where(ident: str, samples: bool, figures: int | None) -> str:
    """Where the data are, and which figures of the page are made from them."""
    if samples:
        where = f"A sample is committed in <code>data/samples/{escape(ident)}/</code>"
        source = "it"
    else:
        where = "No sample is committed"
        source = "the download"
    if figures is None:
        return f"{where}."
    if figures:
        return (
            f"{where}; the figures of this page that name this dataset are made"
            f" from {source}."
        )
    return f"{where}; no figure of this page is drawn from this dataset."


def data_card_markup(card: dict, figures: int | None = None) -> str:
    """The HTML of the data card of ``card`` (a loaded dataset card).

    ``figures`` is the number of figures of the page made from the dataset,
    or None when the card is not shown on a page."""
    ident = card["id"]
    source, rights = card["source"], card["rights"]
    artifacts = card["artifacts"]
    kinds = " ".join(sorted({a["type"] for a in artifacts}))
    rows = [
        (a["name"], a["type"], STATUS_OF_ARTIFACT[a["type"]], a["description"])
        for a in artifacts
    ]
    columns = [
        ("Artifact", "", "s"),
        ("Type", "", "s"),
        ("Figure status", "", "s"),
        ("What it is", "", "s"),
    ]
    sample_dir = SAMPLES_DIR / ident
    where = _where(ident, bool(card.get("samples")) and sample_dir.is_dir(), figures)
    download = (
        f"The full data: <code>./scripts/fetch-data.sh {escape(ident)}</code> "
        "downloads it into <code>data/downloads/</code> and checks its digest. "
        "The site build and the checks never download anything."
    )
    doi = f", DOI {escape(str(source['doi']))}" if source.get("doi") else ""
    items = [
        ("Dataset", escape(card["title"])),
        (
            "Source",
            f'<a href="{escape(source["url"], quote=True)}">{escape(source["url"])}</a>'
            f"{doi}, {escape(source['creator'])}; {escape(source['version'])}",
        ),
        ("Licence", escape(LICENCE_WORDS.get(rights["licence"], rights["licence"]))),
        ("Attribution", escape(rights["attribution"].strip())),
    ]
    notes = (
        f'<a href="{escape(repository_url(), quote=True)}/blob/main/'
        f"{escape(str(card['dossier']), quote=True)}\">the dataset's notes</a>"
        if card.get("dossier")
        else "the dataset's notes"
    )
    for field, title in (
        ("calibration", "Calibration"),
        ("masks", "Masks"),
        ("uncertainty", "Uncertainty"),
    ):
        shown, cut = _record_statement(card[field])
        value = escape(shown)
        if cut:
            value += (
                " The estimates made from these data when the dataset was"
                f" accepted are in {notes}, not on this card: the lab derives"
                " its own."
            )
        items.append((title, value))
    definition = "\n".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in items)
    caption = (
        f"Artifacts of the dataset {card['title']} and the figure status each gives"
    )
    # A closed native disclosure: the card does not stand open before the
    # lab's first observation, and it needs no JavaScript (Issue #707).
    return "\n".join(
        [
            '<details class="data-card-details">',
            f"<summary>Data card: {escape(card['title'])}</summary>",
            f'<section class="data-card" data-dataset="{escape(ident, quote=True)}" '
            f'data-artifacts="{escape(kinds, quote=True)}" '
            f'aria-label="Data card: {escape(card["title"], quote=True)}">',
            f"<dl>{definition}</dl>",
            table_markup(rows, columns, caption),
            f"<p>{where}</p>",
            f"<p>{download}</p>",
            f"<p><strong>No-LLM path.</strong> {escape(NO_LLM_PATH)}</p>",
            "</section>",
            "</details>",
        ]
    )


@dataclass(frozen=True)
class DataCard:
    """As the result of a code cell it renders the data card."""

    markup: str

    def _repr_markdown_(self) -> str:
        return _raw_html(self.markup)


def data_card(dataset: str) -> DataCard:
    """The data card of the dataset ``dataset`` of ``data/registry``.

    Only a dataset with a ``go`` decision has a card a lab may show. Called
    from a cell of a lesson page, the card says which figures of that page
    are made from the dataset (``#| fig-dataset:``). On any other page (the
    sample page ``site/rendering-check.qmd`` is rendered from ``site/``,
    where ``index.qmd`` is the home page) the card says nothing about
    figures, since the file beside it is not the page being rendered.
    """
    card = load_card(REGISTRY_DIR / f"{dataset}.yaml")
    decision = (card.get("decision") or {}).get("value")
    if decision != "go":
        raise ValueError(f"{dataset}: decision is {decision!r}; a lab needs a go")
    page = _lesson_page_here()
    figures = figures_of(dataset, page) if page else None
    return DataCard(data_card_markup(card, figures))


def _lesson_page_here() -> Path | None:
    """The lesson page a cell is running in, or nothing: the ``index.qmd`` of
    the working directory when that directory is under ``lessons/`` of its
    website project. The project is found from the directory, not from the
    repository, so a build from a copy of the sources reads the same page
    (the determinism check builds from one)."""
    directory = Path.cwd().resolve()
    page = directory / PAGE_FILE
    try:
        inside = directory.relative_to(project_root(directory)).parts
    except FileNotFoundError:
        return None
    return page if inside[:1] == ("lessons",) and page.is_file() else None
