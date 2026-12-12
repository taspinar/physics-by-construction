#!/usr/bin/env bash

set -euo pipefail

# Run as on CI: without the user's global or system Git configuration, so a
# test cannot depend on a local Git identity or setting.
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1

source_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
tmp="$(mktemp -d "${TMPDIR:-/tmp}/check-docs-test.XXXXXX")"

cleanup() {
  rm -rf "$tmp"
}
trap cleanup EXIT

fail() {
  echo "check-docs test failed: $*" >&2
  exit 1
}

# A repository with a guide that names an existing script, an existing
# document, and a working file that Git ignores.
setup_repo() {
  local repo="$tmp/$1"

  mkdir -p "$repo/docs" "$repo/scripts" "$repo/.agents/reviews"
  cp "$source_root/scripts/check-docs.sh" "$repo/scripts/check-docs.sh"
  printf '.agents/reviews/\n' >"$repo/.gitignore"
  printf '# Workflow\n' >"$repo/docs/workflow.md"
  {
    printf '# Guide\n\n'
    printf 'Read [the workflow](workflow.md#flow) and run `scripts/check-docs.sh`.\n'
    printf 'A review is stored as `.agents/reviews/feature-1-review-01.json`.\n'
    printf 'A plan is `docs/plans/<issue>.md`; see https://example.org/x.md and `README.md`.\n'
  } >"$repo/docs/guide.md"
  git -C "$repo" init -q -b main
  git -C "$repo" config user.name "Check Docs Test"
  git -C "$repo" config user.email "check-docs-test@example.com"
  git -C "$repo" add .
  git -C "$repo" commit -qm "Seed"
  printf '%s\n' "$repo"
}

# check <repo> [argument...]: runs the check; sets 'status' and '<repo>.out'.
check() {
  local repo="$1"

  shift
  status=0
  (cd "$repo" && ./scripts/check-docs.sh "$@") >"$repo.out" 2>&1 || status=$?
}

# References that hold: a link with an anchor, an existing script, an ignored
# working file, a path with a placeholder, an external link, a bare file name.
repo="$(setup_repo holds)"
check "$repo"
[[ "$status" -eq 0 ]] || {
  cat "$repo.out" >&2
  fail "a guide whose references hold was refused"
}

# A document that another change removed, named in backticks: the case this
# check exists for.
repo="$(setup_repo removed)"
printf 'The principles are in `docs/principles.md`.\n' >>"$repo/docs/guide.md"
git -C "$repo" commit -qam "Name a document"
check "$repo"
[[ "$status" -eq 1 ]] || fail "a path in backticks to a missing file was accepted ($status)"
grep -Fq "docs/guide.md names docs/principles.md" "$repo.out" || fail "the missing file was not named"

# The same path is accepted when the caller says it comes later, by itself or
# by a directory above it.
check "$repo" --later docs/principles.md
[[ "$status" -eq 0 ]] || fail "--later with the path did not accept it"
check "$repo" --later docs
[[ "$status" -eq 0 ]] || fail "--later with a directory above the path did not accept it"
check "$repo" --later scripts
[[ "$status" -eq 1 ]] || fail "--later with another directory accepted the path"

# A broken relative link, resolved from the file that holds it.
repo="$(setup_repo link)"
printf 'See [the map](project-map.md) and [the script](../scripts/check-docs.sh).\n' >>"$repo/docs/guide.md"
git -C "$repo" commit -qam "Add links"
check "$repo"
[[ "$status" -eq 1 ]] || fail "a link to a missing file was accepted ($status)"
grep -Fq "docs/guide.md links to project-map.md" "$repo.out" || fail "the broken link was not named"
if grep -Fq "check-docs.sh, which" "$repo.out"; then fail "a link that holds was reported"; fi

# Every form of a link is read: with a title, in angle brackets, and as the
# definition of a reference link.
repo="$(setup_repo forms)"
{
  printf 'See [one](gone-one.md "A title"), [two](<gone-two.md>), and [three][ref].\n\n'
  printf '[ref]: gone-three.md\n'
  printf '[kept]: workflow.md "The workflow"\n'
} >>"$repo/docs/guide.md"
git -C "$repo" commit -qam "Add links in other forms"
check "$repo"
[[ "$status" -eq 1 ]] || fail "links with a title, in brackets, or by reference were not read ($status)"
for target in gone-one.md gone-two.md gone-three.md; do
  grep -Fq "links to $target" "$repo.out" || fail "the link to $target was not reported"
done
if grep -Fq "links to workflow.md" "$repo.out"; then fail "a reference link that holds was reported"; fi

# A destination with spaces in angle brackets, a definition whose destination
# stands on the next line, and a link that leaves the repository.
repo="$(setup_repo edges)"
printf '# Notes\n' >"$repo/docs/release notes.md"
{
  printf 'See [the notes](<release notes.md>) and [more](<gone notes.md> "Gone").\n\n'
  printf '[held]:\n  workflow.md\n\n'
  printf '[broken]:\n  gone-below.md\n'
} >>"$repo/docs/guide.md"
printf 'Outside: [a sibling](../outside-of-the-repository.md).\n' >"$repo/TOP.md"
git -C "$repo" add .
git -C "$repo" commit -qm "Add edge cases"
check "$repo"
[[ "$status" -eq 1 ]] || fail "edge cases of links were accepted ($status)"
for target in "gone notes.md" gone-below.md ../outside-of-the-repository.md; do
  grep -Fq "links to $target" "$repo.out" || {
    cat "$repo.out" >&2
    fail "the link to '$target' was not reported"
  }
done
if grep -Eq "links to (release notes.md|workflow.md)" "$repo.out"; then
  cat "$repo.out" >&2
  fail "a link that holds was reported"
fi
printf 'A sibling.\n' >"$tmp/outside-of-the-repository.md"
check "$repo"
if grep -Fq "outside-of-the-repository.md" "$repo.out"; then fail "an existing file outside the repository was reported"; fi
rm "$tmp/outside-of-the-repository.md"

# A destination may hold balanced parentheses, and a link that is shown as an
# example, in a fenced code block or in inline code, is not a link.
repo="$(setup_repo shown)"
printf '# Guide, second version\n' >"$repo/docs/guide(v2).md"
{
  printf 'Read [the second version](guide(v2).md) and [a lost one](lost(v3).md "Lost").\n\n'
  printf 'Write a link as `[text](no-such-file.md)`.\n\n'
  printf '```markdown\n[an example](example-that-is-not-there.md)\n[ref]: nowhere.md\n```\n\n'
  printf '~~~\n[another](also-not-there.md)\n~~~\n\n'
  printf 'After the blocks: [gone](gone-after.md).\n'
} >>"$repo/docs/guide.md"
git -C "$repo" add .
git -C "$repo" commit -qm "Show links as examples"
check "$repo"
[[ "$status" -eq 1 ]] || fail "links around code blocks were accepted ($status)"
for target in "lost(v3).md" gone-after.md; do
  grep -Fq "links to $target" "$repo.out" || {
    cat "$repo.out" >&2
    fail "the link to '$target' was not reported"
  }
done
if grep -Eq "guide\(v2\)|no-such-file|example-that-is-not-there|nowhere|also-not-there" "$repo.out"; then
  cat "$repo.out" >&2
  fail "a destination with parentheses that exists, or a link shown as an example, was reported"
fi
[[ "$(grep -c "links to" "$repo.out")" -eq 2 ]] || {
  cat "$repo.out" >&2
  fail "more or fewer links were reported than the two that are broken"
}

# A fence closes only with its own character and at least its own length, so
# another fence inside a block is text, and a link after the block is read.
# Inline code may be delimited by more than one backtick.
repo="$(setup_repo fences)"
{
  printf '```markdown\n~~~\n[inside one](inside-one.md)\n```\n\n'
  printf 'Between: [between](gone-between.md).\n\n'
  printf '````markdown\n```\n[inside two](inside-two.md)\n```\n[still inside](still-inside.md)\n````\n\n'
  printf '~~~~\n~~~\n[inside three](inside-three.md)\n~~~~\n\n'
  printf 'Write ``[text](double-backticks.md)`` or ```[text](triple `one` inside.md)```.\n\n'
  printf 'After: [after](gone-after-fences.md) and an unclosed ``run [open](gone-open.md).\n'
} >>"$repo/docs/guide.md"
git -C "$repo" commit -qam "Nest fences and inline code"
check "$repo"
[[ "$status" -eq 1 ]] || fail "links around nested fences were accepted ($status)"
for target in gone-between.md gone-after-fences.md gone-open.md; do
  grep -Fq "links to $target" "$repo.out" || {
    cat "$repo.out" >&2
    fail "the link to '$target' was not reported"
  }
done
if grep -Eq "inside-one|inside-two|still-inside|inside-three|double-backticks|triple" "$repo.out"; then
  cat "$repo.out" >&2
  fail "a link inside a fenced block or inline code was reported"
fi
[[ "$(grep -c "links to" "$repo.out")" -eq 3 ]] || {
  cat "$repo.out" >&2
  fail "more or fewer links were reported than the three that are broken"
}

# A link is exempt like a path: an ignored working file, a placeholder, and a
# file that comes later, also when the link climbs out of its directory.
repo="$(setup_repo exempt)"
{
  printf 'The [review](../.agents/reviews/feature-1-review-01.json) of [an Issue](plans/<issue>.md).\n'
  printf 'Later: [the approval](../docs/APPROVAL.md).\n'
} >>"$repo/docs/guide.md"
git -C "$repo" commit -qam "Link to working files"
check "$repo"
[[ "$status" -eq 1 ]] || fail "a link to a file that does not exist yet was accepted without --later"
grep -Fq "links to ../docs/APPROVAL.md" "$repo.out" || fail "the link to the later file was not reported"
if grep -Eq "review-01.json|issue" "$repo.out"; then
  cat "$repo.out" >&2
  fail "a link to an ignored file or with a placeholder was reported"
fi
check "$repo" --later docs/APPROVAL.md
[[ "$status" -eq 0 ]] || {
  cat "$repo.out" >&2
  fail "--later did not accept a link that reaches the path through '..'"
}

# Only tracked Markdown files are read, and only paths into a tracked
# top-level directory are judged.
repo="$(setup_repo scope)"
printf 'Not committed: `docs/missing.md`.\n' >"$repo/docs/draft.md"
printf 'Elsewhere: `vendor/readme.md`.\n' >>"$repo/docs/guide.md"
git -C "$repo" commit -qm "Name a path outside the repository layout" -- docs/guide.md
check "$repo"
[[ "$status" -eq 0 ]] || {
  cat "$repo.out" >&2
  fail "an untracked file or a path outside the tracked directories was judged"
}

# The code and the page sources are read too (Issue #676): the docstrings and
# the comments on a line of their own of a Python file, the comments of a
# JavaScript file, and the prose of a page source outside its code cells. A
# path there may also name a .py, .js, or .qmd file. Strings a program uses,
# comments after code, and code cells are not read.
repo="$(setup_repo code)"
mkdir -p "$repo/src/pkg" "$repo/site/learner" "$repo/site/lessons/a" "$repo/site/lessons/b"
printf 'X = 1\n' >"$repo/src/pkg/kept.py"
{
  printf '"""A module that names `src/pkg/kept.py` and ``src/pkg/gone_doc.py``.\n\n'
  printf 'It also names ``docs/gone-in-docstring.md``.\n"""\n\n'
  printf '# A comment on its own line names `src/pkg/gone_comment.py`.\n'
  printf 'PATTERN = re.compile(\n    r"""`src/pkg/in_a_call.py`"""\n)\n'
  printf 'TEXT = """`src/pkg/in_an_assignment.py`"""\n'
  printf 'VALUE = 2  # after code: `src/pkg/after_code.py`\n\n\n'
  printf 'def f():\n    """A function docstring names `site/learner/gone.js`."""\n'
} >"$repo/src/pkg/mod.py"
{
  printf '// A line comment names `site/learner/gone-line.js`.\n'
  printf '/* A block comment names\n   `docs/gone-block.md`. */\n'
  printf 'const s = "`site/learner/in-a-string.js`";\n'
} >"$repo/site/learner/app.js"
printf '# A\n' >"$repo/site/lessons/a/index.qmd"
{
  printf -- '---\ntitle: B\n---\n\n'
  printf 'The code is in `src/pkg/kept.py` and `src/pkg/gone_page.py`; see [A](../a/index.qmd),\n'
  printf '[A as the site has it](../a/index.html), [the root](/lessons/a/), and [gone](../gone/).\n\n'
  printf '```{python}\n# `src/pkg/in_a_cell.py`\n```\n'
} >"$repo/site/lessons/b/index.qmd"
git -C "$repo" add .
git -C "$repo" commit -qm "Code and pages that name files"
check "$repo"
[[ "$status" -eq 1 ]] || fail "missing paths in code and page sources were accepted ($status)"
for expected in \
  "src/pkg/mod.py names src/pkg/gone_doc.py" \
  "src/pkg/mod.py names docs/gone-in-docstring.md" \
  "src/pkg/mod.py names src/pkg/gone_comment.py" \
  "src/pkg/mod.py names site/learner/gone.js" \
  "site/learner/app.js names site/learner/gone-line.js" \
  "site/learner/app.js names docs/gone-block.md" \
  "site/lessons/b/index.qmd names src/pkg/gone_page.py" \
  "site/lessons/b/index.qmd links to ../gone/"; do
  grep -Fq "$expected" "$repo.out" || {
    cat "$repo.out" >&2
    fail "not reported: $expected"
  }
done
if grep -Eq "kept.py|in_a_call|in_an_assignment|after_code|in-a-string|in_a_cell|links to \.\./a/|/lessons/a/" "$repo.out"; then
  cat "$repo.out" >&2
  fail "a path that exists, a string a program uses, a comment after code, or a code cell was reported"
fi
[[ "$(grep -c "check-docs: [^0-9]" "$repo.out")" -eq 8 ]] || {
  cat "$repo.out" >&2
  fail "more or fewer problems were reported than the eight that are real"
}

# A string a program uses is not read wherever its triple quote opens: after
# code on the line (X = """, dedent(f"""), over several lines that start with
# '#' or with a quote. The docstrings after it are still read. In JavaScript,
# a template literal over several lines is not taken for comments.
# (Review finding MIN1 of Issue #676.)
repo="$(setup_repo mid-line-strings)"
mkdir -p "$repo/src/pkg" "$repo/site/learner"
{
  printf '"""A module."""\n\nimport textwrap\n\n'
  printf 'SCRIPT = """#!/usr/bin/env bash\n'
  printf '# a shell comment names `src/pkg/in_a_shell_comment.py`\n'
  printf 'echo "`docs/in-a-script.md`"\n"""\n\n\n'
  printf 'def tree():\n    """A docstring after the script names `src/pkg/gone_after.py`."""\n\n\n'
  printf 'TEXT = textwrap.dedent(f"""\n    # `docs/in-a-dedent.md`\n    """)\n'
  printf 'PAIR = ("""`docs/in-a-pair.md`"""\n        """`docs/in-the-second.md`""")\n\n\n'
  printf 'def g():\n    """Names `docs/gone-in-g.md`."""\n'
} >"$repo/src/pkg/mod.py"
{
  printf 'const page = `\n// `site/learner/in-a-template.js`\n/* `docs/in-a-template.md` */\n`;\n'
  printf '// A comment after it names `site/learner/gone-after.js`.\n'
} >"$repo/site/learner/app.js"
git -C "$repo" add .
git -C "$repo" commit -qm "Strings that open after code"
check "$repo"
[[ "$status" -eq 1 ]] || fail "missing paths after a mid-line string were accepted ($status)"
for expected in \
  "src/pkg/mod.py names src/pkg/gone_after.py" \
  "src/pkg/mod.py names docs/gone-in-g.md" \
  "site/learner/app.js names site/learner/gone-after.js"; do
  grep -Fq "$expected" "$repo.out" || {
    cat "$repo.out" >&2
    fail "not reported: $expected"
  }
done
if grep -Eq "in_a_shell_comment|in-a-script|in-a-dedent|in-a-pair|in-the-second|in-a-template" "$repo.out"; then
  cat "$repo.out" >&2
  fail "a string a program uses was read as prose"
fi
[[ "$(grep -c "check-docs: [^0-9]" "$repo.out")" -eq 3 ]] || {
  cat "$repo.out" >&2
  fail "more or fewer problems were reported than the three that are real"
}

# A Markdown file keeps its own extensions: a .py path there is not judged.
repo="$(setup_repo markdown-extensions)"
printf 'The module `src/pkg/not-judged.py`.\n' >>"$repo/docs/guide.md"
mkdir -p "$repo/src/pkg" && printf 'X = 1\n' >"$repo/src/pkg/kept.py"
git -C "$repo" add .
git -C "$repo" commit -qm "A Markdown file names a module"
check "$repo"
[[ "$status" -eq 0 ]] || {
  cat "$repo.out" >&2
  fail "a .py path in a Markdown file was judged"
}

# A code file of a nested project (a directory with its own pyproject.toml)
# may name a path from that project's root.
repo="$(setup_repo nested)"
mkdir -p "$repo/products/lab/starter/tests"
printf '[project]\nname = "starter"\n' >"$repo/products/lab/starter/pyproject.toml"
printf 'X = 1\n' >"$repo/products/lab/starter/tests/test_task.py"
{
  printf '"""Runs `tests/test_task.py`, but not `tests/test_gone.py`."""\n'
} >"$repo/products/lab/starter/tests/conftest.py"
mkdir -p "$repo/tests" && printf 'Y = 1\n' >"$repo/tests/keep.py"
git -C "$repo" add .
git -C "$repo" commit -qm "A nested project"
check "$repo"
[[ "$status" -eq 1 ]] || fail "a missing path of a nested project was accepted ($status)"
grep -Fq "conftest.py names tests/test_gone.py" "$repo.out" || {
  cat "$repo.out" >&2
  fail "the missing path of the nested project was not reported"
}
if grep -Fq "test_task.py" "$repo.out"; then
  cat "$repo.out" >&2
  fail "a path that exists from the nested project's root was reported"
fi

# The kept records are not read: the history of the roadmap and the records
# of the F160 assessment hold links written for another directory and paths
# of their day. The README of each directory is read.
repo="$(setup_repo records)"
mkdir -p "$repo/docs/roadmap-history" "$repo/docs/reviews/f160/checks"
printf '# History\nSee [the plan](plans/gone.md) and `docs/gone.md`.\n' \
  >"$repo/docs/roadmap-history/phase-01.md"
printf '# Records\nSee `docs/also-gone.md`.\n' >"$repo/docs/reviews/f160/checks/x.md"
printf '# The history\n[Phase 1](phase-01.md)\n' >"$repo/docs/roadmap-history/README.md"
printf '# The records\n' >"$repo/docs/reviews/f160/README.md"
git -C "$repo" add .
git -C "$repo" commit -qm "Records"
check "$repo"
[[ "$status" -eq 0 ]] || {
  cat "$repo.out" >&2
  fail "a kept record of the history or the assessment was read"
}
printf 'The phases are in `docs/roadmap-history/phase-02.md`.\n' \
  >>"$repo/docs/roadmap-history/README.md"
printf 'See `docs/reviews/f160/missing.md`.\n' >>"$repo/docs/reviews/f160/README.md"
git -C "$repo" commit -qam "Name missing files in the READMEs"
check "$repo"
[[ "$status" -eq 1 ]] || fail "a missing path in the README of a kept directory was accepted"
grep -Fq "docs/roadmap-history/README.md names docs/roadmap-history/phase-02.md" "$repo.out" ||
  fail "the README of the history was not read"
grep -Fq "docs/reviews/f160/README.md names docs/reviews/f160/missing.md" "$repo.out" ||
  fail "the README of the records was not read"
# Another directory under docs/reviews/ is read as before.
mkdir -p "$repo/docs/reviews/other"
printf 'See `docs/gone.md`.\n' >"$repo/docs/reviews/other/x.md"
git -C "$repo" add .
git -C "$repo" commit -qm "Another review"
check "$repo"
grep -Fq "docs/reviews/other/x.md names docs/gone.md" "$repo.out" ||
  fail "a document outside the kept directories was not read"

# Refusals.
repo="$(setup_repo refusals)"
check "$repo" --later
[[ "$status" -eq 2 ]] || fail "--later without a path was accepted"
check "$repo" --everything
[[ "$status" -eq 2 ]] || fail "an unknown option was accepted"

echo "check-docs tests passed"
