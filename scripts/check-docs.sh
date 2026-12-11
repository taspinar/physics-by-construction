#!/usr/bin/env bash

# Checks that the Markdown files, the code, and the page sources of the
# repository name files that exist.
#
# For every tracked Markdown file:
#
# - a relative link must lead to a file or directory that exists, seen from
#   the file that holds the link: [text](path), [text](path "title"),
#   [text](<path with spaces>), and the definition of a reference link,
#   [name]: path, also when the path stands on the next line. A destination
#   may hold balanced parentheses. A link that leaves the repository is
#   checked too;
# - a path in backticks that starts with a tracked top-level directory and
#   names a .md, .sh, .conf, .json, .yml, or .yaml file must exist, seen from
#   the root of the repository.
#
# The same holds for the prose of the tracked code and page sources (Issue
# #676, finding A17), where a path in backticks may also name a .py, .js, or
# .qmd file:
#
# - a Python file: its docstrings (a triple-quoted string that begins a
#   statement) and its comments on a line of their own; never a string that
#   a program uses, and never a comment after code;
# - a JavaScript file: its comments that begin a line, // and /* ... */;
# - a page source (.qmd): its text outside fenced code blocks and code cells.
#   A link of a page is read as the site reads it: a destination that starts
#   with '/' is seen from site/, and one that ends in .html names the page
#   source beside it (.qmd) or the directory of its index page.
#
# A path that a code file names may also be seen from the root of the nested
# project the file belongs to: the nearest directory above it with its own
# pyproject.toml, such as a product's starter.
#
# Not read: fenced code blocks, and links inside inline code; they show
# Markdown, they do not use it. Paths in inline code are read: that is how a
# document names a file.
#
# Not read: the records that are kept as they were written, and that no
# feature maintains: the history of the roadmap in docs/roadmap-history/
# (verbatim copies of docs/roadmap.md, whose links were written for docs/),
# and the records of the F160 assessment in docs/reviews/f160/ (Issue #676,
# D2a). The README of each of the two directories is read.
#
# Not checked, for links and for paths alike: anchors, external links, a path
# with a placeholder ('<', '>', '*', '$', '{', '}', '...'), and a path that
# Git ignores, which is a working file. A project also describes files that come later, such as the approval
# of its planning: name those, or a directory that holds them, after --later.

set -euo pipefail

usage() {
  echo "Usage: $0 [--later <path>...]"
  echo
  echo "Checks that the tracked Markdown files, and the docstrings and comments of"
  echo "the code and the prose of the page sources, name files that exist: relative"
  echo "links, and paths in backticks into a tracked top-level directory."
  echo
  echo "--later names paths that need not exist yet; a directory covers what is"
  echo "under it. Example:"
  echo "  $0 --later docs/PLANNING_APPROVAL.md docs/changes"
  exit 2
}

later=()
if [[ $# -gt 0 ]]; then
  [[ "$1" == "--later" ]] || usage
  shift
  [[ $# -gt 0 ]] || usage
  later=("$@")
fi

root="$(git rev-parse --show-toplevel 2>/dev/null)" || {
  echo "Error: not inside a Git repository." >&2
  exit 2
}
cd "$root"

# comes_later <path>: whether the caller named the path or a directory above it.
comes_later() {
  local path="$1"
  local entry

  for entry in ${later[@]+"${later[@]}"}; do
    entry="${entry%/}"
    [[ "$path" == "$entry" || "$path" == "$entry"/* ]] && return 0
  done
  return 1
}

# normalize <path>: prints the path from the root of the repository without
# '.' and '..' parts, whether or not it exists. Fails when it leaves the
# repository.
normalize() {
  local IFS=/
  local parts
  local part
  local kept=()

  read -r -a parts <<<"$1"
  for part in ${parts[@]+"${parts[@]}"}; do
    case "$part" in
      "" | .) ;;
      ..)
        [[ ${#kept[@]} -gt 0 ]] || return 1
        unset "kept[$((${#kept[@]} - 1))]"
        ;;
      *) kept+=("$part") ;;
    esac
  done
  printf '%s\n' "${kept[*]-}"
}

# has_placeholder <path>: whether the path is a pattern, not one file.
has_placeholder() {
  case "$1" in
    *"<"* | *">"* | *"*"* | *'$'* | *"{"* | *"}"* | *"..."*) return 0 ;;
  esac
  return 1
}

# missing <path>: whether a path from the root of the repository is one this
# check should report: it does not exist, does not come later, and is not a
# working file that Git ignores.
missing() {
  [[ ! -e "$1" ]] && ! comes_later "$1" && ! git check-ignore -q "$1"
}

# link_destinations <file>: prints the destination of every link of a
# Markdown file, one per line; a destination in angle brackets keeps them.
# Read: inline links, where a destination may hold balanced parentheses and
# may be followed by a title, and the definitions of reference links, also
# when the destination stands on the next line. Not read: fenced code blocks
# and inline code, which show Markdown instead of using it.
link_destinations() {
  awk '
    function run_length(text, at, mark,    count) {
      count = 0
      while (substr(text, at + count, 1) == mark) count++
      return count
    }
    # Inline code is delimited by runs of backticks of the same length.
    function without_code(line,    out, i, n, len, j, other, closed) {
      out = ""
      i = 1
      n = length(line)
      while (i <= n) {
        if (substr(line, i, 1) != "`") { out = out substr(line, i, 1); i++; continue }
        len = run_length(line, i, "`")
        j = i + len
        closed = 0
        while (j <= n) {
          if (substr(line, j, 1) != "`") { j++; continue }
          other = run_length(line, j, "`")
          if (other == len) { closed = 1; break }
          j += other
        }
        if (closed) { out = out " "; i = j + len } else { out = out substr(line, i, len); i += len }
      }
      return out
    }
    function inline_links(line,    i, n, c, depth, dest, close_at) {
      line = without_code(line)
      n = length(line)
      i = 1
      while (i < n) {
        if (substr(line, i, 2) != "](") { i++; continue }
        i += 2
        while (i <= n && substr(line, i, 1) ~ /[ \t]/) i++
        if (substr(line, i, 1) == "<") {
          close_at = index(substr(line, i), ">")
          if (close_at > 0) { print substr(line, i, close_at); i += close_at }
          continue
        }
        dest = ""
        depth = 0
        while (i <= n) {
          c = substr(line, i, 1)
          if (c == "(") depth++
          else if (c == ")") { if (depth == 0) break; depth-- }
          else if (c ~ /[ \t]/ && depth == 0) break
          dest = dest c
          i++
        }
        if (dest != "") print dest
      }
    }
    # A fenced code block opens with at least three backticks or tildes and
    # closes with a line of the same character, at least as many of them, and
    # nothing else. Another fence inside it is text.
    /^ ? ? ?(```|~~~)/ {
      fence = $0
      sub(/^ +/, "", fence)
      mark = substr(fence, 1, 1)
      count = run_length(fence, 1, mark)
      if (!fenced) {
        fenced = 1; fence_mark = mark; fence_count = count; waiting = 0
        next
      }
      if (mark == fence_mark && count >= fence_count && substr(fence, count + 1) ~ /^[ \t]*$/) fenced = 0
      next
    }
    fenced { next }
    waiting {
      waiting = 0
      if ($0 !~ /^[ \t]*$/) { sub(/^[ \t]+/, ""); print; next }
    }
    /^ ? ? ?\[[^]]+\]:/ {
      sub(/^ ? ? ?\[[^]]+\]:[ \t]*/, "")
      if ($0 == "") waiting = 1; else print
      next
    }
    { inline_links($0) }
  ' "$1"
}

# python_prose <file>: prints the docstrings and the comments on a line of
# their own of a Python file. A docstring is a triple-quoted string that begins
# a statement: it begins a line, outside any bracket, the code line before it,
# if any, does not end in an open bracket, a comma, '=', '+', or a backslash,
# and it has no f or b prefix. A string assigned or passed to a call is what a
# program uses and is not read, nor is a comment after code. Each code line is
# scanned for strings, comments, and brackets, so that a triple-quoted string
# that opens after code (X = """, dedent(""") is followed to its end and not
# read, wherever it starts.
python_prose() {
  awk '
    # scan(line, i): reads a line of code from position i: skips its strings,
    # stops at a comment, counts the brackets, and enters a string that is not
    # a docstring when a triple quote opens and does not close on the line.
    function scan(line, i,    n, c, q, at, j) {
      n = length(line)
      while (i <= n) {
        c = substr(line, i, 1)
        if (c == "#") return
        if (c == "\"" || c == "\047") {
          q = substr(line, i, 3)
          if (q == "\"\"\"" || q == "\047\047\047") {
            at = index(substr(line, i + 3), q)
            if (at) { i += at + 5; continue }
            quote = q
            doc = 0
            return
          }
          j = i + 1
          while (j <= n && substr(line, j, 1) != c) j += (substr(line, j, 1) == "\\") ? 2 : 1
          i = j + 1
          continue
        }
        if (c == "(" || c == "[" || c == "{") depth++
        else if ((c == ")" || c == "]" || c == "}") && depth > 0) depth--
        i++
      }
    }
    quote != "" {
      at = index($0, quote)
      if (at) {
        if (doc) print substr($0, 1, at - 1)
        quote = ""
        doc = 0
        last = "x"
        scan($0, at + 3)
      } else if (doc) print
      next
    }
    match($0, /^[ \t]*[rRuUfFbB]?[rRbBfF]?("""|\047\047\047)/) {
      q = substr($0, RSTART + RLENGTH - 3, 3)
      prefix = substr($0, RSTART, RLENGTH - 3)
      isdoc = (depth == 0 && last !~ /[[({,=+\\]$/ && prefix !~ /[fFbB]/)
      rest = substr($0, RSTART + RLENGTH)
      at = index(rest, q)
      if (at) {
        if (isdoc) print substr(rest, 1, at - 1)
        last = "x"
        scan($0, RSTART + RLENGTH + at + 2)
      } else {
        if (isdoc) print rest
        quote = q
        doc = isdoc
      }
      next
    }
    /^[ \t]*#/ { line = $0; sub(/^[ \t]*#+/, "", line); print line; next }
    /[^ \t]/ {
      last = $0
      sub(/[ \t]*(#.*)?$/, "", last)
      scan($0, 1)
    }
  ' "$1"
}

# js_prose <file>: prints the comments of a JavaScript file that begin a line:
# // comments and /* ... */ blocks; a block comment that opens after code is
# skipped to its end. A template literal (`...`) that spans lines
# is followed to its end and not read, so a line of it that begins with // or
# /* is not taken for a comment.
js_prose() {
  awk '
    # ticks(line, i): reads a line of code from position i and toggles
    # "template" at each backtick outside a quoted string and a comment.
    function ticks(line, i,    n, c, j, at) {
      n = length(line)
      while (i <= n) {
        c = substr(line, i, 1)
        if (template) {
          if (c == "\\") { i += 2; continue }
          if (c == "`") template = 0
          i++
          continue
        }
        if (substr(line, i, 2) == "//") return
        if (substr(line, i, 2) == "/*") {
          at = index(substr(line, i + 2), "*/")
          if (!at) { skip = 1; return }
          i += at + 3
          continue
        }
        if (c == "`") { template = 1; i++; continue }
        if (c == "\"" || c == "\047") {
          j = i + 1
          while (j <= n && substr(line, j, 1) != c) j += (substr(line, j, 1) == "\\") ? 2 : 1
          i = j + 1
          continue
        }
        i++
      }
    }
    template { ticks($0, 1); next }
    skip {
      at = index($0, "*/")
      if (at) { skip = 0; ticks($0, at + 2) }
      next
    }
    open {
      at = index($0, "*/")
      if (at) { print substr($0, 1, at - 1); open = 0; ticks($0, at + 2) } else print
      next
    }
    /^[ \t]*\/\*/ {
      line = $0
      sub(/^[ \t]*\/\*+/, "", line)
      at = index(line, "*/")
      if (at) {
        print substr(line, 1, at - 1)
        ticks(line, at + 2)
      } else { print line; open = 1 }
      next
    }
    /^[ \t]*\/\// { line = $0; sub(/^[ \t]*\/\/+/, "", line); print line; next }
    { ticks($0, 1) }
  ' "$1"
}

# without_fences <file>: prints a Markdown or page source without its fenced
# code blocks and code cells, by the fence rules of link_destinations.
without_fences() {
  awk '
    function run_length(text, at, mark,    count) {
      count = 0
      while (substr(text, at + count, 1) == mark) count++
      return count
    }
    /^ ? ? ?(```|~~~)/ {
      fence = $0
      sub(/^ +/, "", fence)
      mark = substr(fence, 1, 1)
      count = run_length(fence, 1, mark)
      if (!fenced) { fenced = 1; fence_mark = mark; fence_count = count; next }
      if (mark == fence_mark && count >= fence_count && substr(fence, count + 1) ~ /^[ \t]*$/) fenced = 0
      next
    }
    !fenced
  ' "$1"
}

# prose <file>: prints the text of a file that names other files.
prose() {
  case "$1" in
    *.py) python_prose "$1" ;;
    *.js) js_prose "$1" ;;
    *.qmd) without_fences "$1" ;;
    *) cat "$1" ;;
  esac
}

# set_nested <file>: sets 'nested' to the nearest directory above a file,
# below the root of the repository, that has its own pyproject.toml, or to
# nothing if there is none. Sets a variable rather than printing, so that it
# costs no subshell per file.
set_nested() {
  local directory="$1"

  nested=""
  while [[ "$directory" == */* ]]; do
    directory="${directory%/*}"
    [[ -f "$directory/pyproject.toml" ]] && { nested="$directory"; return 0; }
  done
  return 0
}

top_levels="$(git ls-files | sed -n 's|/.*||p' | sort -u)"
problems=0

problem() {
  echo "check-docs: $*" >&2
  problems=$((problems + 1))
}

scratch="$(mktemp "${TMPDIR:-/tmp}/check-docs.XXXXXX")"
trap 'rm -f "$scratch"' EXIT

# page_target <resolved>: prints the file a link of a page source names: the
# page source of an .html destination, or the directory of an index page.
page_target() {
  local resolved="$1"

  case "$resolved" in
    index.html | */index.html) printf '%s\n' "${resolved%index.html}." ;;
    *.html) printf '%s\n' "${resolved%.html}.qmd" ;;
    *) printf '%s\n' "$resolved" ;;
  esac
}

# frozen <file>: whether the file is a kept record that the check does not read.
frozen() {
  case "$1" in
    docs/roadmap-history/README.md | docs/reviews/f160/README.md) return 1 ;;
    docs/roadmap-history/* | docs/reviews/f160/*) return 0 ;;
  esac
  return 1
}

while IFS= read -r file; do
  [[ -f "$file" ]] || continue
  frozen "$file" && continue
  directory="$(dirname "$file")"
  case "$file" in
    *.md)
      text="$file"
      extensions='md|sh|conf|json|ya?ml'
      nested=""
      ;;
    *)
      prose "$file" >"$scratch"
      text="$scratch"
      extensions='md|sh|conf|json|ya?ml|py|js|qmd'
      set_nested "$file"
      ;;
  esac

  while IFS= read -r target; do
    # A destination in angle brackets may hold spaces; otherwise it is the
    # first word, and a title may follow it.
    if [[ "$target" == "<"*">"* ]]; then
      target="${target#<}"
      target="${target%%>*}"
    else
      target="${target%%[[:space:]]*}"
    fi
    case "$target" in
      http://* | https://* | mailto:* | "#"* | "") continue ;;
    esac
    target="${target%%#*}"
    target="${target%%\?*}"
    [[ -n "$target" ]] || continue
    has_placeholder "$target" && continue
    if [[ "$file" == *.qmd && "$target" == /* ]]; then
      resolved="$(normalize "site/$target")" || resolved=""
    elif [[ "$target" == /* ]]; then
      resolved="$(normalize "$target")" || resolved=""
    else
      resolved="$(normalize "$directory/$target")" || resolved=""
    fi
    if [[ -z "$resolved" ]]; then
      # The link leaves the repository, or is its root: nothing to exempt,
      # the destination has to be there.
      [[ -e "$directory/$target" ]] || problem "$file links to $target, which does not exist"
      continue
    fi
    [[ "$file" == *.qmd ]] && resolved="$(page_target "$resolved")"
    ! missing "$resolved" || problem "$file links to $target, which does not exist"
  done < <(grep -q ']' "$text" && link_destinations "$text" || true)

  while IFS= read -r path; do
    has_placeholder "$path" && continue
    case "$path" in
      /* | "~"* | ../* | ./*) continue ;;
    esac
    [[ "$path" == */* ]] || continue
    grep -Fxq "${path%%/*}" <<<"$top_levels" || continue
    [[ -n "$nested" && -e "$nested/$path" ]] && continue
    ! missing "$path" || problem "$file names $path, which does not exist"
  done < <(
    grep -oE '`[^` ]+`' "$text" | tr -d '`' | sed -E 's/[.,:;]+$//' |
      grep -E "\.($extensions)\$" | sort -u || true
  )
done < <(git ls-files '*.md' '*.qmd' '*.py' '*.js')

if [[ "$problems" -gt 0 ]]; then
  echo "check-docs: $problems problem(s). Correct the reference, or name the path after --later when the file comes later." >&2
  exit 1
fi
echo "check-docs: the Markdown files, code, and page sources name only files that exist."
