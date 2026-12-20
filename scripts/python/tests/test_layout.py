"""
File: scripts/python/tests/test_layout.py

Description: The repository's layout, tested.  The tests guard three things
that no tool of this repository checks yet, as follows:

  +  LICENSE holds the terms of the Apache License 2.0 unchanged, so that
     GitHub's license detection reads the repository as Apache-2.0;
  +  the permission for the files under templates/ is stated in the same
     words in LICENSE, NOTICE and templates/README.md, the three places a
     reader meets it, so that no copy of it drifts from the others;
  +  no configuration of an AI assistant is tracked (a CLAUDE.md, an
     AGENTS.md, a .claude/ or an .agents/ directory): a contributor keeps
     such files outside the repository, and an ignore rule that let one in
     would otherwise go unseen.

  Standard library only; `make test` runs it, and `make check` with it.

Design Principles:
  Pure functions over texts and paths, tested directly; the reads (a file,
  the list of tracked paths) are at the edges, in the tests themselves.
"""

from __future__ import annotations

import hashlib
import subprocess
import unittest
from pathlib import Path
from typing import Iterable, Optional

ROOT: Path = Path(__file__).resolve().parents[3]

# The SHA-256 of the Apache License 2.0 from its first line through "END OF
# TERMS AND CONDITIONS", in UTF-8, as https://www.apache.org/licenses/LICENSE-2.0.txt
# served it on 2026-12-19.  GitHub's detector (licensee 9.18.0, measured the
# same day) ignores what follows that line, the appendix and the permission
# for templates/, and matches the rest exactly; a change above it costs the
# repository its detected license.
APACHE_TERMS_SHA256: str = "0cec06e0e55fbc3dc5cee4fca9b607f66cb8f4e4dbcf3b3c013594dd156732e9"
END_OF_TERMS: str = "END OF TERMS AND CONDITIONS"

# The permission for templates/ begins and ends with these words in each of
# its three places; the test compares what lies between, so the wording is
# written once in each file and never in this one.
PERMISSION_START: str = "The files under the directory templates/ of this repository"
PERMISSION_END: str = "is made under both licenses."
PERMISSION_FILES: tuple[str, ...] = ("LICENSE", "NOTICE", "templates/README.md")

AGENT_CONFIGURATION: frozenset[str] = frozenset({"CLAUDE.md", "AGENTS.md", ".claude", ".agents"})


def terms_of(text: str) -> Optional[str]:
    """The license's terms: the text through its one END OF TERMS line."""
    if text.count(END_OF_TERMS) != 1:
        return None
    return text[: text.index(END_OF_TERMS) + len(END_OF_TERMS)]


def sha256(text: str) -> str:
    """The SHA-256 of a text in UTF-8, in hexadecimal."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def flattened(text: str) -> str:
    """The text with Markdown's backquotes dropped and every run of white
    space, a line break included, made one space."""
    return " ".join(text.replace("`", "").split())


def permission_in(text: str) -> Optional[str]:
    """The permission's words as one line, when the text states it once."""
    flat = flattened(text)
    if flat.count(PERMISSION_START) != 1:
        return None
    start = flat.index(PERMISSION_START)
    end = flat.find(PERMISSION_END, start)
    return None if end < 0 else flat[start : end + len(PERMISSION_END)]


def agent_configuration(paths: Iterable[str]) -> tuple[str, ...]:
    """The paths that are, or lie under, a file of an AI assistant's
    configuration."""
    return tuple(p for p in paths if AGENT_CONFIGURATION & set(p.split("/")))


def tracked_paths(root: Path) -> tuple[str, ...]:
    """The paths of the repository's files: git's index in a checkout, and
    every file in a tree without one (a source archive, which has no
    .git and no files but its own).  In a checkout a failure of git fails
    the test rather than falling back to the tree, where untracked files
    (an assistant's configuration that a contributor links into the
    checkout, say) would be read as tracked."""
    if (root / ".git").exists():
        listing = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True
        )
        return tuple(p for p in listing.stdout.decode("utf-8").split("\0") if p)
    return tuple(str(p.relative_to(root)) for p in root.rglob("*") if p.is_file())


def read(path: str) -> str:
    """A file of the repository, as text."""
    return (ROOT / path).read_text(encoding="utf-8")


class TheLicense(unittest.TestCase):
    def test_license_holds_the_apache_terms_unchanged(self) -> None:
        terms = terms_of(read("LICENSE"))
        self.assertIsNotNone(terms, f"LICENSE has no single line {END_OF_TERMS!r}")
        self.assertEqual(sha256(terms or ""), APACHE_TERMS_SHA256)

    def test_terms_of_finds_one_end_line_only(self) -> None:
        self.assertEqual(terms_of(f"a\n{END_OF_TERMS}\nb"), f"a\n{END_OF_TERMS}")
        self.assertIsNone(terms_of("a"))
        self.assertIsNone(terms_of(f"{END_OF_TERMS}\n{END_OF_TERMS}"))


class ThePermissionForTemplates(unittest.TestCase):
    def test_each_place_states_it_in_the_same_words(self) -> None:
        found = {path: permission_in(read(path)) for path in PERMISSION_FILES}
        missing = [path for path, words in found.items() if words is None]
        self.assertEqual(missing, [], "these files do not state the permission once")
        self.assertEqual(len(set(found.values())), 1, f"the permission differs: {found}")

    def test_wrapping_and_backquotes_do_not_count(self) -> None:
        markdown = f"Intro.\n\n{PERMISSION_START.replace('templates/', '`templates/`')}\n   x\n{PERMISSION_END}\n"
        self.assertEqual(permission_in(markdown), f"{PERMISSION_START} x {PERMISSION_END}")
        self.assertIsNone(permission_in("no permission here"))
        self.assertIsNone(permission_in(f"{PERMISSION_START} with no end"))


class NoAgentConfiguration(unittest.TestCase):
    def test_none_is_tracked(self) -> None:
        self.assertEqual(agent_configuration(tracked_paths(ROOT)), ())

    def test_the_names_are_found_at_any_depth(self) -> None:
        paths = ("CLAUDE.md", "a/AGENTS.md", ".claude/settings.json", "x/.agents/skills/s", "docs/agents.md")
        self.assertEqual(agent_configuration(paths), paths[:4])


if __name__ == "__main__":
    unittest.main()
