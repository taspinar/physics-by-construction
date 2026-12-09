"""No address disappears when the lesson order changes (Issue #708): every
page source of the base is still a page source, the lessons among them are
the lessons of the learning path at the same directories, and the pages
that #708 adds are the two introductions."""

from support import page_sources
from support.paths import SITE_SOURCE

from pbc.authoring.path import LearningPath


def _pages() -> set[str]:
    return {
        page.relative_to(SITE_SOURCE).as_posix()
        for page in SITE_SOURCE.rglob("*.qmd")
        if not any(part.startswith(("_", ".")) for part in page.parts)
    }


def test_every_page_of_the_base_keeps_its_address():
    assert set(page_sources.PAGES) <= _pages()


def test_the_pages_added_by_the_order_change_are_the_two_introductions():
    added = set(page_sources.ADDED_BY_708)
    assert added <= _pages()
    assert not added & set(page_sources.PAGES)
    # Every lesson of the base is a lesson of the path at its own directory:
    # the order moved no lesson, its strand and order stay identifiers.
    lessons = {lesson.page for lesson in LearningPath.read(SITE_SOURCE).lessons}
    base_lessons = {page for page in page_sources.PAGES if page.startswith("lessons/")}
    assert base_lessons <= lessons
