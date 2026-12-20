<!-- File: README.md -->

# agda-paper-kit

[![check](https://github.com/formalverification/agda-paper-kit/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/formalverification/agda-paper-kit/actions/workflows/check.yml)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](./LICENSE)

Tools for a paper and its Agda companion, by which a reader can see what was
checked and check it again.

A paper states results.  Its Agda companion, the public repository that
holds the paper's own Agda, checks some of them: some as stated, some in a
narrower form or under a hypothesis the paper does not make, and some not
at all.  A reader who wants to rely on the paper needs to know which, and
needs to be able to run the check again without the authors' help.  The
tools planned here are for that: they say which claims of a paper its
companion checks, compute the paper's account of it from the development
rather than leaving it to be typed, and let a reader rerun every check from
a release.

## What exists today

Nothing but the plan.  This repository holds its licenses, its build, its
CI, and its plan, [`docs/GITHUB_PROJECT.md`](docs/GITHUB_PROJECT.md); each
tool is an issue of the plan, built and reviewed on its own.  The first
tools come from a posted paper and its companion: W. DeMeo and R. Freese,
*No free lattice contains an infinite ascending chain of copies of FL(3)*,
[arXiv:2611.18541][paper], and [ualib/agda-deans-problem][deans], where they
are shell scripts with that paper's constants written in.  The plan makes
each a command with its constants as arguments, keeps the tests it has, and
proves it by running it where it came from, with the same output.

The plan's seven milestones are as follows:

1.  **The repository**: its licenses, build, CI and plan (this state).
2.  **The checks a companion carries**: the options check (every module
    carries the one options pragma, no postulate, and no pragma that
    switches a check off) and the names check (the README's table of
    results agrees with the module that re-exports them, and every name in
    it resolves, by a probe that Agda scope-checks); then
    ualib/agda-deans-problem runs them in place of its own copies.
3.  **The first release**, `v0.1.0`, with a citation file and a DOI.
4.  **The screen and the exit check**: the screen of a text bound for a
    public repository, the exit check of everything a repository shows,
    and a pre-push hook, each reading its patterns from a file the user
    names.
5.  **The claims inventory**: a documented schema with a validator, and a
    generator of a paper's tables of what is checked.
6.  **The dependency figure of a theorem**, generated and checked from a
    graph of what the theorem's proof uses, read from the assumptions report
    planned for agda-native-air.
7.  **The templates**: a paper and its companion.

## How a repository will take it

A paper's repository and its companion will take this repository as a
[Nix][] flake input at a tag, and call its commands from their own
`Makefile`, with their own constants as arguments.  In a `flake.nix`, once
the first release exists, that will read as follows:

    inputs.agda-paper-kit.url = "github:formalverification/agda-paper-kit/v0.1.0";

A pin, never a copy.  A script copied into a new repository is edited for
its new home, and from then on it and its source drift apart: a fix made in
one never reaches the other.  The two copies of the options check
show the start of it: the script in [ualib/agda-lattices][lattices-safety]
at its tag `v0.3.0` and the one in [ualib/agda-deans-problem][deans-safety]
at `v0.1.1` differ in the name of the one file they skip, which is right
for each home and is exactly what a command takes as an argument.  A pin
takes every fix by moving one line, and a paper's release names the tag its
checks ran with.  This repository takes its own plan engine,
[williamdemeo/github-project][github-project], the same way.

## What it will not hold

+  **A list of names to screen for**.  The screen and the exit check are
   engines: each reads its patterns from a file named on its command line,
   refuses to run without one, and is tested with patterns its tests plant.
   What a user must not publish stays with that user.
+  **An analyzer of assumptions**, which would report what each theorem's
   proof assumes.  It is planned for [agda-native-air][], beside the export
   of Agda's elaborated output that it would read; this repository will read
   only its JSON report.
+  **A paper's own text or Agda**, which belong in the paper's repository
   and its companion.

## Checking this repository

The toolchain is the repository's Nix flake, so a machine with Nix 2.28 or
later, with flakes enabled, needs nothing else:

    git clone https://github.com/formalverification/agda-paper-kit.git
    cd agda-paper-kit
    nix develop --command make check

`make check` is the gate, and the one command CI runs.  It runs the plan's
lint, then this repository's own tests (of its layout, for now: the license
text, the permission for `templates/`, and no assistant's configuration
tracked); it exits 0 when both pass.  `nix develop --command make help`
lists every target.

`flake.lock` pins every tool the shell provides: Python 3.13, GNU make, git,
gh, and the plan engine, which puts `gh-project-lint` and its two siblings on
the shell's PATH.  The engine is a flake input pinned at a commit of
williamdemeo/github-project, and it follows this flake's nixpkgs, so one
Python serves both.

## The plan

[`docs/GITHUB_PROJECT.md`](docs/GITHUB_PROJECT.md) holds the milestones,
the labels and the issues, each issue with what it takes, what it gives,
the public source it starts from, and criteria a stranger can run.  The
plan engine creates them on GitHub from the file, and mirrors their state
back into it; both are the maintainer's.  A change to the plan is proposed
by a pull request that edits the file.

## Contributing

[`CONTRIBUTING.md`](CONTRIBUTING.md) says how a change is proposed, the
conventions a change follows, and the commands that check it.

## Licenses

+  **The code**, which is everything not named below (`flake.nix`,
   `flake.lock`, the `Makefile`, `scripts/`, `.github/` and `.gitignore`),
   is licensed under the Apache License 2.0, in [`LICENSE`](LICENSE).
+  **The documentation**, which is `README.md`, `CONTRIBUTING.md` and the
   Markdown files under `docs/`, is licensed under the Creative Commons
   Attribution 4.0 International License, in
   [`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt).
+  **The files under `templates/`** are licensed under the Zero-Clause BSD
   License as well as under the Apache License 2.0, so that a repository
   made from a template need carry no notice; the permission is stated at
   the end of `LICENSE`, in [`NOTICE`](NOTICE) and in
   [`templates/README.md`](templates/README.md).

`NOTICE` names the copyright holder and will name every file taken from
another work, with its source.

[agda-native-air]: https://github.com/formalverification/agda-native-air
[deans]: https://github.com/ualib/agda-deans-problem
[deans-safety]: https://github.com/ualib/agda-deans-problem/blob/6bfb190edfd81b83c1ee7b8f47a495bdb85f4328/scripts/check-safety.sh
[github-project]: https://github.com/williamdemeo/github-project
[lattices-safety]: https://github.com/ualib/agda-lattices/blob/61c41de7bb64cec24ac7f16221388d820270f7a3/scripts/check-safety.sh
[Nix]: https://nixos.org/
[paper]: https://arxiv.org/abs/2611.18541
