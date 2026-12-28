"""Reproduces lessons on this machine and compares them with the site CI built (F112).

    uv run python tools/audit/reproduce_lessons.py --commit <sha> --run <CI run> \\
        --work <dir> (--all | --in-detail | <slot or strand/directory> ...)
    uv run python tools/audit/reproduce_lessons.py --commit <sha> --run <CI run> \\
        --work <dir> --collect docs/reviews/f112/reproduction.json

The full verification reproduces every lesson on the machine that built the
site. This command does it on another one: a clone from GitHub of the audited
commit, with its own ``uv sync`` and its own Lean packages, against the
artifacts ``github-pages`` and ``built-site-record`` of the CI run of that
commit, unpacked and checked by ``scripts/fetch-built-site.sh``. ``--work`` is
a directory outside this checkout; it keeps the clone, the site, and one
record per lesson, so that a run that stopped continues with the lessons that
have no record (``--again`` makes them anew). Run it alone: never beside
another verification.

For each lesson it runs the experiment as the page's own command names it and
renders the page. ``compare_with_page`` of ``tests/support/experiments.py``,
the comparison of the site checks, compares the results with CI's page.
A lesson is in one class, and the classes are never added together:

- ``identical``: the page, its files, and the results, byte for byte;
- ``equal-at-precision``: other bytes, but the same text, every number equal
  at the precision the page shows, and the data of every widget equal within
  ``WIDGET_TOLERANCE``;
- ``differs``: a number, a text, or a file of the page that is not CI's;
- ``failed``: a command did not finish with success.

A figure with other bytes is compared as an image: how many pixels differ,
and by how much. That is reported and does not choose the class.

``--in-detail`` takes the lessons of ``DETAILED`` instead, each in a new directory
with every command of the page exactly as shown, from ``git clone`` on.
"""

import argparse
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))

from support import experiments  # noqa: E402

from pbc.authoring.path import Lesson, read_lessons  # noqa: E402

REPOSITORY = "https://github.com/taspinar/physics-by-construction.git"
IDENTICAL, EQUAL = "identical", "equal-at-precision"
DIFFERS, FAILED = "differs", "failed"
CLASSES = (IDENTICAL, EQUAL, DIFFERS, FAILED)
# The largest relative difference of a number in the data of a widget, which
# the page does not show with all its digits. Set before the first run: far
# above the round-off of a double (1e-16), far below any displayed digit.
WIDGET_TOLERANCE = 1e-9
# In place of a relative difference: a text, a truth value, or the shape of the
# data differs, or a number is not finite.
NOT_A_NUMBER = "something other than a finite number differs"
# The lessons reproduced in detail, by slot, each with what it adds: one per
# course, one per method path, one Lean lesson, and one more measured-data lab.
DETAILED = {
    "M5": "the integrators that later simulations use",
    "T8": "a lab: a fit to tracked particles, beside a seeded simulation",
    "W5": "sums over the phases of an aperture",
    "EM8": "a lab: a fit to a measured complex impedance",
    "FL3": "a flow field stepped in time until it sheds vortices",
    "Q1": "a complex wave function stepped in time",
    "AST1": "orbits of three bodies, where a small difference can grow",
    "MAT2": "eigenvalues from the linear algebra library",
    "SA5": "the replay of a recorded agent run",
    "MD4": "a sparse regression that chooses its terms",
    "RR4": "a pipeline of several stages on recorded data",
    "AE5": "statistics and their intervals over many runs",
    "L1": "an experiment and Lean proofs on one page",
    "FL7": "a lab: in the trial a few pixels of one figure differed visibly",
}

_COMMANDS = re.compile(
    r'<pre class="[^"]*reproduce-commands[^"]*"[^>]*>(.*?)</pre>', re.DOTALL
)
_SCRIPT = re.compile(r"<(script|style)\b.*?</\1>", re.DOTALL)
_STYLESHEET = re.compile(r"bootstrap-[0-9a-f]{32}\.min\.css")
_OTHER_BYTES = re.compile(r"the figure \S+ is not the page's, byte for byte")
_WIDGET = re.compile(r"the data of the widget (\S+) is not the page's")
# What would point uv at the environment of this checkout.
_OWN_ENVIRONMENT = ("UV_PROJECT", "UV_PROJECT_ENVIRONMENT", "VIRTUAL_ENV")


class CommandFailed(Exception):
    """A command of a lesson did not finish with success."""


def run(command: str, cwd: Path, env: dict[str, str]) -> float:
    """Run ``command`` as a reader's shell would; the seconds it took."""
    started = time.monotonic()
    done = subprocess.run(
        ["bash", "-eo", "pipefail", "-c", command],
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
    )
    if done.returncode != 0:
        raise CommandFailed(f"{command}\n{done.stdout[-3000:]}")
    return round(time.monotonic() - started, 1)


def reader_environment() -> dict[str, str]:
    return {k: v for k, v in os.environ.items() if k not in _OWN_ENVIRONMENT}


# --- The comparison ------------------------------------------------------------


def commands_of(page: Path) -> list[str]:
    """Every command of the last section of a built page, in its order."""
    text = page.read_text(encoding="utf-8")
    return [
        line
        for block in _COMMANDS.findall(text)
        for line in unescape(re.sub(r"<[^>]+>", "", block)).strip().splitlines()
    ]


def page_text(html: str) -> list[str]:
    """The words of the main part of a page, without its scripts."""
    main = html[html.find("<main") : html.find("</main>")]
    return unescape(re.sub(r"<[^>]+>", " ", _SCRIPT.sub(" ", main))).split()


def compare_images(ours: Path, theirs: Path) -> dict:
    """How two pictures differ: the pixels, and the largest step of 0 to 255."""
    with Image.open(ours) as a, Image.open(theirs) as b:
        first, second = (np.asarray(i.convert("RGBA")).astype(int) for i in (a, b))
    if first.shape != second.shape:
        return {"size": [list(first.shape[:2]), list(second.shape[:2])]}
    steps = np.abs(first - second).max(axis=2)
    return {
        "pixels": int(steps.size),
        "pixels_that_differ": int((steps > 0).sum()),
        "largest_step": int(steps.max()),
    }


def _leaves(ours: object, theirs: object) -> Iterator[tuple[object, object]]:
    if isinstance(ours, dict) and isinstance(theirs, dict) and set(ours) == set(theirs):
        for key in ours:
            yield from _leaves(ours[key], theirs[key])
    elif (
        isinstance(ours, list) and isinstance(theirs, list) and len(ours) == len(theirs)
    ):
        for a, b in zip(ours, theirs, strict=True):
            yield from _leaves(a, b)
    else:
        yield ours, theirs


def relative_difference(ours: object, theirs: object) -> float | str:
    """The largest relative difference of two widgets' numbers, or
    :data:`NOT_A_NUMBER` when anything but a finite number differs: JSON has
    no infinity."""
    largest = 0.0
    for a, b in _leaves(ours, theirs):
        if a == b:
            continue
        numbers = all(
            isinstance(x, int | float) and not isinstance(x, bool) for x in (a, b)
        )
        if not numbers or not (math.isfinite(a) and math.isfinite(b)):
            return NOT_A_NUMBER
        largest = max(largest, abs(a - b) / max(abs(a), abs(b)))
    return largest


def compare_files(ours: Path, theirs: Path) -> tuple[list[dict], list[str]]:
    """The files beside two built pages: those with other bytes, a picture
    with its pixels, and what is missing, extra, or of another size."""
    names = [
        {p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file()}
        - {"index.html"}
        for d in (ours, theirs)
    ]
    problems = [f"the page has no file {n}" for n in sorted(names[1] - names[0])]
    problems += [f"CI's page has no file {n}" for n in sorted(names[0] - names[1])]
    changed = []
    for name in sorted(names[0] & names[1]):
        if (ours / name).read_bytes() == (theirs / name).read_bytes():
            continue
        entry = {"file": name}
        if name.endswith(".png"):
            entry |= compare_images(ours / name, theirs / name)
            if "size" in entry:
                problems.append(f"the picture {name} has another size")
        changed.append(entry)
    return changed, problems


def compare_results(results: Path, page: Path, source: Path) -> tuple[dict, list[str]]:
    """The results of an experiment against CI's page, by the comparison of
    the site checks: the widgets with other data, and what differs in a number
    or a text. A figure's bytes are compared as pictures, elsewhere."""
    widgets, problems = {}, []
    for problem in experiments.compare_with_page(results, page, source):
        widget = _WIDGET.fullmatch(problem)
        if widget:
            name = widget.group(1)
            data = json.loads((results / f"{name}.json").read_text(encoding="utf-8"))
            shown = experiments._widget(
                page.read_text(encoding="utf-8"), page.parent, name
            )
            widgets[name] = relative_difference(data, shown)
            if widgets[name] == NOT_A_NUMBER or widgets[name] > WIDGET_TOLERANCE:
                problems.append(f"{problem} within {WIDGET_TOLERANCE:g}")
        elif not _OTHER_BYTES.fullmatch(problem):
            problems.append(problem)
    return widgets, problems


def class_of(problems: list[str], same_bytes: bool) -> str:
    if problems:
        return DIFFERS
    return IDENTICAL if same_bytes else EQUAL


def compare_pages(ours: Path, theirs: Path) -> dict:
    """Two built pages: ``identical``, ``stylesheet-name`` when nothing but
    the name of the site's stylesheet differs, or ``other``; and the first
    words of the text that differ."""
    first, second = (p.read_text(encoding="utf-8") for p in (ours, theirs))
    if first == second:
        return {"html": "identical", "text": []}
    if _STYLESHEET.sub("", first) == _STYLESHEET.sub("", second):
        return {"html": "stylesheet-name", "text": []}
    words, shown = page_text(first), page_text(second)
    text = [f"{a} | {b}" for a, b in zip(words, shown, strict=False) if a != b][:20]
    if len(words) != len(shown):
        text.append(f"{len(words)} words | {len(shown)} words")
    return {"html": "other", "text": text}


# --- The setup -----------------------------------------------------------------


def fetch_site(work: Path, commit: str, run_id: str) -> Path:
    """The site of the CI run, checked against its record; fetched once."""
    site, artifacts = work / "site", work / "artifacts"
    marker = work / "site.json"
    if marker.is_file():
        if json.loads(marker.read_text()) != {"commit": commit, "run": run_id}:
            raise SystemExit(f"{work} holds the site of another run; take a new --work")
        return site
    shown = subprocess.run(
        ["gh", "run", "view", run_id, "--json", "headSha,event,conclusion"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    record = json.loads(shown.stdout)
    if record != {"headSha": commit, "event": "push", "conclusion": "success"}:
        raise SystemExit(
            f"run {run_id} is no successful push run of {commit}: {record}"
        )
    shutil.rmtree(artifacts, ignore_errors=True)
    for name in ("github-pages", "built-site-record"):
        subprocess.run(
            ["gh", "run", "download", run_id, "-n", name, "-D", str(artifacts)],
            cwd=ROOT,
            check=True,
        )
    subprocess.run(
        [str(ROOT / "scripts/fetch-built-site.sh"), str(artifacts)],
        env={**os.environ, "PBC_SITE_DIR": str(site)},
        check=True,
    )
    marker.write_text(json.dumps({"commit": commit, "run": run_id}))
    return site


class Setup:
    """The clone of the audited commit, with the reader's environment in it
    and the environment that renders pages beside it."""

    def __init__(self, work: Path, commit: str):
        self.clone = work / "clone"
        self.reader = reader_environment()
        self.render = {
            **self.reader,
            "UV_PROJECT_ENVIRONMENT": str(work / "render-env"),
        }
        self._lean = work / "lean-built"
        if not (self.clone / ".git").is_dir():
            run(f"git clone --quiet {REPOSITORY} {self.clone}", work, self.reader)
        run(f"git checkout --quiet {commit}", self.clone, self.reader)
        run("uv sync --locked --no-dev", self.clone, self.reader)
        run("uv sync --locked", self.clone, self.render)
        # Every lesson then runs against these environments without a sync.
        self.reader["UV_NO_SYNC"] = self.render["UV_NO_SYNC"] = "1"

    def lean(self) -> None:
        """The clone's own Lean packages and proofs, built once."""
        if not self._lean.is_file():
            run("./scripts/check-lean.sh", self.clone, self.render)
            self._lean.touch()


# --- One lesson ----------------------------------------------------------------


def _in_the_clone(setup: Setup, lesson: Lesson, page: Path, results: Path) -> dict:
    """The page's experiment and the render of the page, side by side, then
    the page's Lean commands."""
    experiment, lean = experiments.split_footer_commands(commands_of(page))
    if lean or "lean" in lesson.methods:
        setup.lean()

    def compute() -> float:
        shutil.rmtree(setup.clone / "results", ignore_errors=True)
        seconds = run(experiment, setup.clone, setup.reader)
        shutil.move(setup.clone / "results", results)
        return seconds

    with ThreadPoolExecutor(2) as pool:
        render = pool.submit(
            run,
            f"uv run --locked quarto render site/{lesson.page}",
            setup.clone,
            setup.render,
        )
        computed = pool.submit(compute) if experiment else None
        seconds = {"render": render.result()}
        if computed:
            seconds["experiment"] = computed.result()
    if lean:
        seconds["lean"] = run("\n".join(lean), setup.clone / "lean", setup.reader)
    return seconds


def reproduce(setup: Setup, site: Path, work: Path, lesson: Lesson) -> dict:
    page = site / lesson.page.replace(".qmd", ".html")
    results = work / "results" / lesson.id
    shutil.rmtree(results, ignore_errors=True)
    results.parent.mkdir(exist_ok=True)
    seconds = _in_the_clone(setup, lesson, page, results)
    ours = setup.clone / "site" / "_site" / page.relative_to(site)
    pages = compare_pages(ours, page)
    files, problems = compare_files(ours.parent, page.parent)
    problems += [f"the text differs: {words}" for words in pages["text"]]
    widgets: dict = {}
    if results.is_dir():
        source = setup.clone / "site" / lesson.page
        widgets, other = compare_results(results, page, source)
        problems += other
        for figure in sorted(results.glob("*.png")):
            shown = ours.parent / "index_files/figure-html"
            shown /= figure.name.replace(".png", "-output-1.png")
            # compare_with_page reports a figure that is missing.
            if shown.is_file() and figure.read_bytes() != shown.read_bytes():
                problems.append(f"{figure.name}: the experiment's is not the page's")
    same = pages["html"] == "identical" and not files and not widgets
    return {
        "class": class_of(problems, same),
        "html": pages["html"],
        "files_with_other_bytes": files,
        "widgets": widgets,
        "problems": problems,
        "seconds": seconds,
    }


def reproduce_in_detail(site: Path, work: Path, lesson: Lesson) -> dict:
    """Every command of the page, exactly as shown, in a new directory."""
    page = site / lesson.page.replace(".qmd", ".html")
    commands = commands_of(page)
    place = work / "detail" / lesson.id
    shutil.rmtree(place, ignore_errors=True)
    place.mkdir(parents=True)
    seconds = run("\n".join(commands), place, reader_environment())
    clone = place / Path(REPOSITORY).stem
    results = clone / "results"
    widgets, problems, files = {}, [], []
    if results.is_dir():
        widgets, problems = compare_results(results, page, clone / "site" / lesson.page)
        for figure in sorted(results.glob("*.png")):
            shown = page.parent / "index_files/figure-html"
            shown /= figure.name.replace(".png", "-output-1.png")
            if shown.is_file() and figure.read_bytes() != shown.read_bytes():
                files.append({"file": figure.name, **compare_images(figure, shown)})
        kept = work / "detail-results" / lesson.id
        shutil.rmtree(kept, ignore_errors=True)
        kept.parent.mkdir(exist_ok=True)
        shutil.move(results, kept)
    shutil.rmtree(place)
    problems += [f"{f['file']} has another size" for f in files if "size" in f]
    return {
        "class": class_of(problems, not files and not widgets),
        "commands": commands,
        "files_with_other_bytes": files,
        "widgets": widgets,
        "problems": problems,
        "seconds": {"all": seconds},
    }


# --- The run -------------------------------------------------------------------


def chosen(lessons: list[Lesson], names: list[str]) -> list[Lesson]:
    """The lessons named by a slot or by "strand/directory", in that order."""
    index = {
        str(Path(lesson.page).parent.relative_to("lessons")): lesson
        for lesson in lessons
    }
    index |= {lesson.slot: lesson for lesson in lessons if lesson.slot}
    if unknown := [name for name in names if name not in index]:
        raise SystemExit(f"no such lesson: {', '.join(unknown)}")
    return [index[name] for name in names]


def collect(records: list[dict], lessons: list[Lesson], detail: list[dict]) -> dict:
    """One file from the records: the classes apart, the lessons without a
    record named, and every lesson with what differs."""

    def summary(found: list[dict]) -> dict:
        classes = Counter(record["class"] for record in found)
        figures = [f for r in found for f in r.get("files_with_other_bytes", [])]
        changed = [f for f in figures if f.get("pixels_that_differ", 0) > 0]
        return {
            "lessons": len(found),
            "classes": {name: classes[name] for name in CLASSES},
            "html": dict(
                sorted(Counter(r["html"] for r in found if "html" in r).items())
            ),
            "files_with_other_bytes": len(figures),
            "pictures_with_other_pixels": len(changed),
            "largest_step_of_a_pixel": max(
                (f["largest_step"] for f in changed), default=0
            ),
        }

    done = {record["lesson"] for record in records}
    return {
        "every_lesson": summary(records),
        "without_a_record": [item.id for item in lessons if item.id not in done],
        "in_detail": summary(detail),
        "records": records,
        "detailed_records": detail,
    }


def serialised(found: dict) -> str:
    """The record as standard JSON, which has no NaN and no infinity."""
    return json.dumps(found, indent=1, ensure_ascii=False, allow_nan=False) + "\n"


def _records(directory: Path, lessons: list[Lesson]) -> list[dict]:
    files = [directory / f"{lesson.id}.json" for lesson in lessons]
    return [json.loads(f.read_text(encoding="utf-8")) for f in files if f.is_file()]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("lessons", nargs="*", help="a slot, or strand/directory")
    parser.add_argument("--commit", required=True, help="the audited commit, in full")
    parser.add_argument("--run", required=True, help="the CI run that built its site")
    parser.add_argument("--work", required=True, type=Path)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--in-detail", action="store_true")
    parser.add_argument("--again", action="store_true")
    parser.add_argument("--collect", type=Path, metavar="FILE")
    options = parser.parse_args()
    if bool(options.lessons) + options.all + bool(options.collect) != 1 and not (
        options.in_detail and not options.all and not options.collect
    ):
        parser.error("name lessons, or give one of --all, --in-detail, --collect")
    work = options.work.resolve()
    if work.is_relative_to(ROOT):
        parser.error("--work must be outside this checkout")
    work.mkdir(parents=True, exist_ok=True)
    site = fetch_site(work, options.commit, options.run)
    # Fails on another commit: every page names the one it was built from.
    setup = Setup(work, options.commit) if not options.collect else None
    lessons = read_lessons(work / "clone" / "site")
    folders = work / "records", work / "detailed-records"
    if options.collect:
        found = {
            "commit": options.commit,
            "ci_run": options.run,
            **collect(
                _records(folders[0], lessons), lessons, _records(folders[1], lessons)
            ),
        }
        options.collect.write_text(serialised(found), encoding="utf-8")
        shown = {k: v for k, v in found.items() if not k.endswith("records")}
        print(json.dumps(shown, indent=1))
        return 0
    names = options.lessons or (list(DETAILED) if options.in_detail else [])
    todo = chosen(lessons, names) if names else lessons
    folder = folders[options.in_detail]
    folder.mkdir(exist_ok=True)
    bad = 0
    for number, lesson in enumerate(todo, 1):
        file = folder / f"{lesson.id}.json"
        if file.is_file() and not options.again:
            continue
        try:
            found = (
                reproduce_in_detail(site, work, lesson)
                if options.in_detail
                else reproduce(setup, site, work, lesson)
            )
        except CommandFailed as error:
            found = {"class": FAILED, "problems": [str(error)]}
        record = {
            "lesson": lesson.id,
            "slot": lesson.slot,
            "machine": f"{platform.system()} {platform.release()} {platform.machine()}",
            **found,
        }
        file.write_text(serialised(record), encoding="utf-8")
        bad += record["class"] in (DIFFERS, FAILED)
        print(f"{number}/{len(todo)} {lesson.id}: {record['class']}", flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
