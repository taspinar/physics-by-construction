"""The kept records of Issue #676, D2a: verbatim copies that no feature
maintains, under docs/roadmap-history/ and docs/reviews/f160/.

scripts/review-feature.sh leaves every file of the two directories but a
README out of the reviewer's diff, and scripts/check-docs.sh does not read
them. The freeze tests (tests/unit/test_roadmap_history.py and
tests/unit/test_f160_records.py) compare what this module finds with the
SHA-256 each recorded, so that no file is changed, added, or removed
unseen."""

import hashlib
from pathlib import Path

# The files no freeze covers: a README stays in the reviewer's diff, and
# macOS writes .DS_Store, which .gitignore keeps out of the repository.
UNFROZEN = {"README.md", ".DS_Store"}


def kept_files(directory: Path) -> dict[str, str]:
    """The SHA-256 of every file under the directory but a README, of any
    type and at any depth, by its path relative to the directory."""
    return {
        path.relative_to(directory).as_posix(): hashlib.sha256(
            path.read_bytes()
        ).hexdigest()
        for path in directory.rglob("*")
        if path.is_file() and path.name not in UNFROZEN
    }
