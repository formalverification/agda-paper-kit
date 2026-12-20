<!-- File: CONTRIBUTING.md -->

# Contributing to agda-paper-kit

This repository will hold tools for a paper and its Agda companion; today it
holds their plan.  This guide says how a change is proposed, the conventions
a change follows, and the commands that check it.  Read the
[README](README.md) first, for what the repository is for and what it will
not hold.

## Before you start

+  **The plan comes first**.  Each tool is an issue of the plan,
   [`docs/GITHUB_PROJECT.md`](docs/GITHUB_PROJECT.md), with what it takes,
   what it gives, the source it starts from, and its acceptance criteria.
   Work on a tool starts from its issue.
+  **Open an issue first** for anything larger than a small correction: a
   new tool, a change to a tool's arguments, output or exits, or a change to
   the plan.  It lets the maintainer say where the work fits, or that it is
   already under way.
+  **Everything here is public at once and for good**: every file, commit
   message, branch name, pull request and comment.  Write nothing you may
   not publish, and nothing about a work that its authors have not made
   public.

## The environment

The toolchain is the repository's Nix flake: Nix 2.28 or later, with flakes
enabled, and nothing else.

    git clone https://github.com/formalverification/agda-paper-kit.git
    cd agda-paper-kit
    nix develop

The dev shell pins Python 3.13, GNU make, git, gh, and the plan engine
(`gh-project-lint`, `gh-project-populate` and `gh-project-update`), all by
`flake.lock`.  Run every command below inside it, or prefix it with
`nix develop --command`.

## The checks

`make check` is the gate, and CI runs exactly it, on an empty runner, inside
the dev shell with the runner's environment dropped:

    nix develop --ignore-environment --command make check

It runs two targets, which can also be run alone, as follows:

+  `make lint` checks the plan's structure, offline.  It must report no
   error and no warning.
+  `make test` runs the tests under `scripts/python/tests/`, with Python's
   own `unittest`.

`make populate-dry` shows what the plan would create on GitHub, and changes
nothing.  `make populate` and `make update`, which change GitHub and the
plan's generated regions, are the maintainer's.

## The workflow

1.  Fork the repository, or, with write access, make a branch named for the
    issue: `NNN-short-description`, where `NNN` is the issue's number.
2.  Make commits that each do one thing, each message a one-line summary
    and, when the change is not trivial, a paragraph saying what and why.
3.  Run `nix develop --command make check`.
4.  Open a pull request against `main` that names its issue and says what
    it changes and how it was checked.

The workflow `check` (`.github/workflows/check.yml`) must pass, and the
maintainer reviews every pull request and merges it.

## Conventions

### Prose

The README, this guide, the plan and the comments in code follow one house
style, as follows:

+  two spaces after the period that ends a sentence;
+  `+` for a bulleted list, with the text indented by three spaces;
+  no em-dash: a semicolon joins two sentences, a colon introduces what
   follows, and commas or parentheses set off a phrase;
+  a sentence that introduces a list with a colon says "the following:" or
   "as follows:";
+  punctuation outside bold (`**this**.`, not `**this.**`);
+  American spelling (behavior, judgment, normalize), and the plain word
   rather than the fashionable one;
+  Markdown wrapped at about 80 columns, with reference-style links whose
   definitions close the file;
+  every file opens with a header naming its path: `<!-- File: path -->` in
   Markdown, `File: path` in the docstring or the first comment of code.

A text posted to GitHub (an issue, a pull request, a comment) is not
wrapped, since GitHub keeps each line break: one line per paragraph and per
item.

### Code

+  **Python** lives under `scripts/python/`, with its tests in
   `scripts/python/tests/`.  It uses the standard library alone, carries
   type annotations throughout, and keeps a pure core with its effects
   (files, processes, the exit status) at the edges, a failure being
   returned as a value rather than raised.
+  **A shell script** passes shellcheck, and its cases run in CI.
+  **Every tool** is a command with its constants as arguments, exits 0
   when the check passes, 1 when it fails with each failure printed, and 2
   when it cannot run, so that an error is never a pass.
+  **No pattern for a screen** is committed here: the screen and the exit
   check (Milestone 4 of the plan) search a text for what a user must not
   publish, and each user's list stays with that user.  The tests plant
   patterns of their own, which are invented words.
+  **A file taken from another work** keeps its notices and says what was
   changed, and `NOTICE` names it with its source at a commit, as section 4
   of the Apache License 2.0 asks.
+  **The configuration of an AI assistant** (a `CLAUDE.md`, an `AGENTS.md`,
   a `.claude/` or `.agents/` directory) is kept outside the repository,
   since it is each contributor's own and not part of the project; a test
   refuses it.  Stage files by path rather than with `git add -A`,
   so that nothing an editor or an assistant left in the tree is
   committed.

## License

Under section 5 of the Apache License 2.0, a contribution you submit is
licensed under the same terms, unless you state otherwise.  A contribution
to the documentation (`README.md`, this guide and the Markdown files under
`docs/`) is licensed under CC-BY-4.0, and a contribution to a file under
`templates/` under both the Apache License 2.0 and the Zero-Clause BSD
License, as [`LICENSE`](LICENSE) states at its end.
