<!-- File: docs/GITHUB_PROJECT.md -->
<!--
The plan of this repository, in the grammar of the plan engine,
williamdemeo/github-project.  Handwritten prose records the structure and the
dependencies.  After the first `make populate`, the generated regions mirror
the issues as GitHub has them, and `make update` replaces their contents;
before it they hold the proposed issue bodies.  Structure lives here; state
(issue numbers, open or closed, assignees) lives on GitHub.
-->

# agda-paper-kit: GitHub Project Roadmap

**Project Title**: agda-paper-kit: tools for a paper and its Agda companion

**Repository**: `formalverification/agda-paper-kit`

## Summary

A paper states results, and its Agda companion (the public repository that
holds the paper's own Agda) checks some of them.  The tools of this
repository say which, and let a reader run the check again: the checks a
companion carries, an inventory of a paper's claims with the tables it
gives, a figure of a proof's dependencies checked against the development,
the screens a public repository runs before it publishes, and templates for
a new paper and its companion.  A paper's repository and a companion take
the tools by a pin, a flake input at a tag, and never by a copy.

The tools come from a first paper and its companion, arXiv:2611.18541 and
ualib/agda-deans-problem, where they exist as scripts with that paper's
constants written in.  The plan makes each a command with its constants as
arguments, keeps the tests it has, and proves it by running it where it came
from with the same output.

Seven milestones, as follows:

1.  **The repository**: its licenses, build, CI and this plan.
2.  **The checks a companion carries**: the options check and the names
    check, as commands; then ualib/agda-deans-problem runs them in place of
    its copies.
3.  **The first release**: `v0.1.0`, with a citation file and a DOI, held
    to seven tests.
4.  **The screen and the exit check**: the engines, with no pattern in this
    repository.
5.  **The claims inventory**: a schema, its validator, and a generator of a
    paper's tables.
6.  **The dependency figure of a theorem**, generated and checked from the
    graph of the assumptions report planned for agda-native-air.
7.  **The templates**: a paper and its companion.

## Scope and decisions

+  **Tools are pinned, not copied**.  A paper's repository or a companion
   takes this repository as a flake input at a tag and calls its commands,
   with its own constants as arguments.  A copied script is edited for its
   new home and then drifts from its source, and each fix stays in the copy
   it was made in; a pin takes every fix by moving one line.  This
   repository takes the plan engine, williamdemeo/github-project, the same
   way.
+  **No screen pattern lives here**.  The screen and the exit check are
   engines: they read their patterns from a file named on the command line,
   refuse to run without one, and their tests plant patterns of their own.
   The list of what a user must not publish stays with that user.
+  **The analyzer is elsewhere**.  A report of what each theorem's proof
   assumes, with the graph between definitions it is computed from, is
   planned for formalverification/agda-native-air, beside the export of
   Agda's elaborated output that it will read.  This repository will read
   only that report's JSON.
+  **The Python is pinned with the tools**.  The dev shell pins Python 3.13,
   and every tool is written for the standard library alone, so a pin of
   this repository fixes the interpreter its tools were tested on.  A check
   that comes in as a shell script stays one, with its cases, and
   shellcheck runs over it in CI.
+  **The licenses**.  The code is under the Apache License 2.0, the
   documentation under CC-BY-4.0, and the files under `templates/` under the
   Zero-Clause BSD License as well, so that a repository made from a
   template carries no notice.  A file taken from another work keeps its
   notices and says what was changed, and `NOTICE` names it with its source
   at a commit.
+  **A release closes each milestone from the third on**, by the procedure
   M3-1 writes: a tag, a GitHub release and a version DOI, so that a pin can
   name every component.
+  **Not here**: a paper's own text or Agda; the analyzer; any list of names
   to screen for.

## Labels

The `milestone-N-*` labels are load-bearing: populate attaches them, and
update uses them to decide which generated region an issue belongs to.  The
others are topic labels.

- `milestone-1-repository` (1d76db): Milestone 1: The repository.
- `milestone-2-companion-checks` (1d76db): Milestone 2: The checks a companion carries.
- `milestone-3-first-release` (1d76db): Milestone 3: The first release.
- `milestone-4-exit-check` (5319e7): Milestone 4: The screen and the exit check.
- `milestone-5-inventory` (5319e7): Milestone 5: The claims inventory.
- `milestone-6-figure` (5319e7): Milestone 6: The dependency figure of a theorem.
- `milestone-7-templates` (0e8a16): Milestone 7: The templates.
- `tool` (e99695): A command of this repository, with its tests.
- `release` (fbca04): A release, its procedure, or what a release must pass.
- `upstream` (c5def5): Needs work in another repository, or is done there.
- `documentation` (0075ca): Improvements or additions to documentation

## Milestones

### Milestone 1: The repository

**Description**:

Give the repository what every later issue stands on: its licenses, a dev
shell that pins the Python and the plan engine, the gate `make check`, a CI
workflow on an empty runner, this plan, and the guides for its readers and
contributors.  It holds no tool.

**Exit criterion**:

GitHub reports the license as Apache-2.0; `nix develop --ignore-environment
--command make check` passes from a fresh clone and in CI; and the plan's
issues are on GitHub.

### Milestone 2: The checks a companion carries

**Description**:

A companion checks two things that a run of Agda does not show: that every
module is held to the same options, and that the README's tables of the
paper's results name what the development defines.  ualib/agda-deans-problem
has both checks, as shell scripts with its constants written in.  This
milestone makes each a command of this repository, with those constants as
arguments and the source's test cases; then the companion runs the pinned
commands in place of its copies, with the same output.

**Exit criterion**:

On a branch of ualib/agda-deans-problem that pins this repository and holds
no copy of either script, `make check` passes and prints the same summary
line of the options check and the same last line of the names check as the
companion prints at its tag `v0.1.1`.

### Milestone 3: The first release

**Description**:

Make the repository pinnable and citable by a tag: a release procedure, a
changelog, a citation file, a stated contract for each command, a form for
defects with a boundary of support, a stranger's run of the README, and then
`v0.1.0` with a DOI.  The release comes before the larger components so that
a companion can pin a tag of the two checks, so that the inventory's parity
test can run against a release, and so that each later milestone ships by
the same procedure.

**Exit criterion**:

The seven tests that M3-1 states pass on `v0.1.0`, and the main branch of
ualib/agda-deans-problem pins `v0.1.0`.

### Milestone 4: The screen and the exit check

**Description**:

Everything pushed to a public repository is public at once and for good:
its files, its commit messages, its branch names, and every text on its
GitHub pages.  This milestone gives the engines of three checks, with no
pattern in this repository: the screen of a text, the exit check of a whole
repository, and a pre-push hook that screens what a push sends.  Each reads
its patterns from a file named on the command line, so each user keeps a
list where that user keeps it, and a missing list is an error, never a
pass.

**Exit criterion**:

Each engine's tests pass with planted patterns; the exit check, run on a
clone of this repository with no pattern file, exits 2; and a release tags
the three commands.

### Milestone 5: The claims inventory

**Description**:

A claims inventory says which of a paper's claims its companion checks: one
row for each claim, with how much of it Agda checks and the Agda names that
check it.  This milestone makes the inventory a documented schema with a
validator, and adds a generator that writes the paper's tables from it, from
the build's labels and from the list of names that the companion's names
check resolved, so that a paper's account of what is checked is computed,
not typed.

**Exit criterion**:

The two tables of the section "The formal development" of
arXiv:2611.18541v2 are written byte for byte from an inventory in the
schema, and a release tags the generator.

### Milestone 6: The dependency figure of a theorem

**Description**:

A figure of what a theorem's proof uses, box by box, is a claim about the
development, and it should be checked like one.  From the graph between
definitions that the assumptions report planned for agda-native-air will
give, this milestone computes what a chosen proof reaches, contracts it to
the paper's results, reduces it, writes the figure's source, and checks a
figure edited by hand against the graph.  The report is that repository's
work, not yet begun, and this milestone waits for it.

**Exit criterion**:

The two dependency figures of arXiv:2611.18541v2 pass the check unchanged,
and a release tags the commands.

### Milestone 7: The templates

**Description**:

Two thin templates, for a paper and for its companion, from which a new pair
of repositories starts with this repository's tools pinned at a tag, never
copied, and with the issue templates of a paper's review.

**Exit criterion**:

CI makes a repository from each template and runs its checks on an example
with one theorem, and a release tags the templates.

### Milestone dependencies

An arrow from A to B means that B needs A; a dotted arrow, that B needs a
part of A.  Every milestone needs Milestone 1.

```mermaid
graph TD
  M1["M1 The repository"]
  M2["M2 The checks a companion carries"]
  M3["M3 The first release"]
  M4["M4 The screen and the exit check"]
  M5["M5 The claims inventory"]
  M6["M6 The dependency figure of a theorem"]
  M7["M7 The templates"]
  ANA["agda-native-air: the assumptions report, planned"]
  M1 --> M2
  M2 --> M3
  M1 --> M4
  M2 -. the list of resolved names .-> M5
  M5 -. the schema .-> M6
  ANA --> M6
  M3 -. the release procedure .-> M7
  M4 --> M7
  M5 --> M7
  M6 --> M7
```

### Dependencies between issues

Each milestone has one graph below, drawn by hand from the dependencies
lines of its issues; `make update` never touches these graphs.  An arrow
from A to B means that B needs A, and an arrow that follows from others is
omitted.  Only the dependencies inside a milestone are drawn.  What a
milestone's issues need from outside it is named in a line above its graph,
as their dependencies lines state it, except for M1-1, the setup, which
every issue waits on.  An issue's dependencies line is the authority: when
one changes, the graph of its milestone changes with it, and so does the
line above the graph.

#### M1: The repository

The milestone has one issue.

```mermaid
graph TD
  M1_1["M1-1 The repository: its licenses, build, CI and plan"]
```

#### M2: The checks a companion carries

```mermaid
graph TD
  M2_1["M2-1 The options check, as a command"]
  M2_2["M2-2 The names check, as a command"]
  M2_3["M2-3 ualib/agda-deans-problem runs the pinned checks"]
  M2_1 --> M2_3
  M2_2 --> M2_3
```

#### M3: The first release

M3-2 needs M2-1 and M2-2; M3-4 needs M2-3.

```mermaid
graph TD
  M3_1["M3-1 The release procedure and its seven tests"]
  M3_2["M3-2 The contract of each command, and the form for defects"]
  M3_3["M3-3 A stranger's run of the README"]
  M3_4["M3-4 The release v0.1.0"]
  M3_2 --> M3_3
  M3_1 --> M3_4
  M3_3 --> M3_4
```

#### M4: The screen and the exit check

```mermaid
graph TD
  M4_1["M4-1 The screen of a text"]
  M4_2["M4-2 The exit check of a repository"]
  M4_3["M4-3 The pre-push hook"]
  M4_1 --> M4_2
  M4_1 --> M4_3
```

#### M5: The claims inventory

M5-2 needs M2-2.

```mermaid
graph TD
  M5_1["M5-1 The schema of a claims inventory, and its validator"]
  M5_2["M5-2 The generator of a paper's tables"]
  M5_1 --> M5_2
```

#### M6: The dependency figure of a theorem

M6-1 needs M2-2, and the assumptions report planned for agda-native-air;
M6-2 needs M5-1.

```mermaid
graph TD
  M6_1["M6-1 The graph of a proof, and its figure"]
  M6_2["M6-2 The check of a dependency figure"]
  M6_1 --> M6_2
```

#### M7: The templates

M7-1 needs M2-1, M2-2, M3-1, M4-2 and M4-3; M7-2 needs M5-2 and M6-2.

```mermaid
graph TD
  M7_1["M7-1 The companion's template"]
  M7_2["M7-2 The paper's template"]
  M7_3["M7-3 The review's issue templates"]
  M7_1 --> M7_3
  M7_2 --> M7_3
```

### The order of work

The order is as follows:

1.  **At once, after the setup**: M2-1, M2-2 and M4-1, which need nothing
    but M1-1, and M3-1, which needs only the procedure's sources.
2.  **Then the first release**: M2-3 once both checks exist; M3-2 and M3-3;
    then M3-4, whose tag, release and DOI are the maintainer's.
3.  **Then, side by side**: M4-2 and M4-3, after M4-1; M5-1, then M5-2,
    which needs the list of names that M2-2 writes.
4.  **When agda-native-air's assumptions report exists**: M6-1, then
    M6-2.
5.  **Last**: M7-1 and M7-2, then M7-3.

## Issues

The stable identifiers below become GitHub title prefixes.  Dependencies
refer to these identifiers until GitHub numbers exist.

## Milestone 1: The repository

<!-- BEGIN GENERATED: milestone-1 -->

### Issue M1-1: The repository: its licenses, build, CI and plan (#2)

**Labels**: `documentation`, `milestone-1-repository`

The setup pull request.  It gives the repository its licenses (the Apache License 2.0 for the code, CC-BY-4.0 for the documentation, and a permission for the files under `templates/` to be copied with no condition), a dev shell that pins Python 3.13, git, gh and the plan engine, the gate `make check` with the first tests of the repository's layout, one CI workflow, this plan, the README and the contributor's guide.  It holds no tool.

**Dependencies**: None.

Acceptance criteria are as follows:

+  [ ] `gh api repos/formalverification/agda-paper-kit/license --jq .license.spdx_id` prints `Apache-2.0`.
+  [ ] `nix develop --ignore-environment --command make check` passes from a fresh clone: the plan's lint with no warning, and the layout tests.
+  [ ] The workflow `check` passes on the pull request, on a runner with no cache it can read or write.
+  [ ] The wording of the permission for `templates/` is approved.
+  [ ] After the merge, `make populate` creates the plan's labels, milestones and issues, and one `make update`, which rewrites the generated regions as GitHub stores the new issues, is committed on its own.

<!-- END GENERATED: milestone-1 -->

## Milestone 2: The checks a companion carries

<!-- BEGIN GENERATED: milestone-2 -->

### Issue M2-1: The options check, as a command (#3)

**Labels**: `milestone-2-companion-checks`, `tool`

Without running Agda, check that every module of a development carries one options pragma, by default `{-# OPTIONS --without-K --exact-split --safe #-}`, as its only active `OPTIONS` pragma and ahead of its first declaration, and that its code holds no `postulate` and no pragma that switches a check off (`TERMINATING`, `NO_POSITIVITY_CHECK` and the others).  Agda's `--safe` refuses most of this when it runs; the check makes the claim visible without Agda, and it is what holds a module to `--exact-split`, which no importing module enforces.

**What it takes**.  The source directory; the file name of the aggregator (the module that imports every other module of the development, which the build generates), which the check leaves out; the pragma, when it is not the default; and the directories, if any, whose modules may add `--lossy-unification` to it.

**What it gives**.  A command on the PATH of any dev shell that takes this repository as a flake input, and a flake app, with the exits of its source: 0 with a one-line summary, 1 with each failure, and 2 for a directory that holds no module.

**What it starts from**.  [`scripts/check-safety.sh`][safety] (141 lines) and its 30 cases in [`scripts/test-check-safety.sh`][safety-test] of ualib/agda-deans-problem at its tag `v0.1.1`.  The same script is in ualib/agda-lattices at `v0.3.0`, differing only in the aggregator's name.  It moves as a shell script: under section 4 of the Apache License 2.0 it keeps its notices and says what was changed, and `NOTICE` names it and its source.

**Dependencies**: M1-1.

Acceptance criteria are as follows:

+  [ ] Each of the source's 30 cases passes against the command, run with the aggregator's name and the directory of examples as arguments; new cases cover each argument.
+  [ ] On the source tree of ualib/agda-deans-problem at `v0.1.1`, the command prints `safety: 38 modules, each with the pragma and no postulate or unsafe pragma`, the line the companion's own script prints there; on ualib/agda-lattices at `v0.3.0` it prints the same line with 111 modules.
+  [ ] shellcheck passes on the script, and CI runs the cases.
+  [ ] The README says how a repository calls the command, with its arguments.

[safety]: https://github.com/ualib/agda-deans-problem/blob/6bfb190edfd81b83c1ee7b8f47a495bdb85f4328/scripts/check-safety.sh

[safety-test]: https://github.com/ualib/agda-deans-problem/blob/6bfb190edfd81b83c1ee7b8f47a495bdb85f4328/scripts/test-check-safety.sh

---

### Issue M2-2: The names check, as a command (#4)

**Labels**: `milestone-2-companion-checks`, `tool`

In a companion, check that the README's table of results and the module that re-exports the paper's results list the same results in the same order, and that every name in the README's tables resolves in the module its row gives, by a probe file that Agda scope-checks.  Agda reports a name that a module does not export as a warning and still exits 0, so the check reads Agda's output, and a control probe, which names what a module does not export, must draw that warning first, so that the check is seen to see one.  Then write the list of names it resolved, with the commit it checked, for a paper's tools to read (M5-2, M6-1).

**What it takes**.  The README and the heading of its section of tables; the file of the module that re-exports the results; the control's module and a name that module does not export; and the `agda` to run, which is the companion's own.

**What it gives**.  A command and a flake app, exiting 0 with a one-line summary, 1 with each failure, and 2 on an input it cannot read; and the list of resolved names, in a documented format.

**What it starts from**.  [`scripts/check-paper.sh`][paper-check] (160 lines) of ualib/agda-deans-problem at `v0.1.1`, which has no tests of its own, and the README's section "The paper's results and their names" there.

**Dependencies**: M1-1.

Acceptance criteria are as follows:

+  [ ] On ualib/agda-deans-problem at `v0.1.1`, with the arguments that stand for the script's constants, the command's last line is `check-paper: 48 results agree with DeansProblem.Paper; 207 names resolve in 40 modules`, as the companion's README gives it.
+  [ ] Cases on a small development under the tests: tables that agree; a row out of order; a name that does not resolve; a control that draws no warning, which must fail the check.  The parsing of the README and of the module is tested without Agda; the cases that run Agda run in a CI job of their own, under the Agda 2.9.0 that the companion pins, read from a public binary cache and writing to none.
+  [ ] The list of resolved names is documented (its format, and the commit it records) and written for `v0.1.1`.
+  [ ] The README says how a repository calls the command, with its arguments.

[paper-check]: https://github.com/ualib/agda-deans-problem/blob/6bfb190edfd81b83c1ee7b8f47a495bdb85f4328/scripts/check-paper.sh

---

### Issue M2-3: ualib/agda-deans-problem runs the pinned checks (#5)

**Labels**: `milestone-2-companion-checks`, `upstream`

The milestone's acceptance test, run where the checks came from.  A branch of ualib/agda-deans-problem takes this repository as a flake input and calls the two commands of M2-1 and M2-2 in place of `scripts/check-safety.sh` and `scripts/check-paper.sh`, which it deletes, with its own constants as arguments.

**What it takes**.  This repository pinned at a commit of its main branch, since no release exists yet.

**What it gives**.  A pull request in ualib/agda-deans-problem, opened as a draft.  M3-4 moves its pin to `v0.1.0`, and it merges then.

**Dependencies**: M2-1, M2-2.

Acceptance criteria are as follows:

+  [ ] On the branch, `nix develop --command make check` passes, and prints the options check's summary line and the names check's last line as the companion prints them at `v0.1.1`: `safety: 38 modules, each with the pragma and no postulate or unsafe pragma` and `check-paper: 48 results agree with DeansProblem.Paper; 207 names resolve in 40 modules`.
+  [ ] The branch holds no copy of either script, and its README and `CONTRIBUTING.md` name the pinned commands.
+  [ ] The companion's CI passes on the pull request.

<!-- END GENERATED: milestone-2 -->

## Milestone 3: The first release

<!-- BEGIN GENERATED: milestone-3 -->

### Issue M3-1: The release procedure and its seven tests (#6)

**Labels**: `milestone-3-first-release`, `release`

Write down what a release of this repository is, and the seven tests every release must pass, in this repository's terms.  `RELEASING.md` gives the procedure, from a merged main branch to a tag, a GitHub release whose notes are `docs/releases/vX.Y.Z.md`, and a version DOI from Zenodo; and the rule for versions (before `v1.0.0`, a minor version adds a command or changes an argument, an output or an exit, and a patch version changes none of them).  `CHANGELOG.md` has one entry per version, newest first, in three parts: what was added, what changed, and what a user must change, which says "nothing" when nothing.  `CITATION.cff` gives the metadata for citing the repository.

The seven tests are as follows:

1.  **The release**.  From the release's page alone, a reader finds the tag, the version DOI and the concept DOI, and resolves both; `CITATION.cff` at the tag names the version, its date and both DOIs; `CHANGELOG.md` has its entry; and from a fresh clone at the tag, and from Zenodo's archive of it, `nix develop --ignore-environment --command make check` exits 0.
2.  **Installation**.  A repository whose machine has Nix 2.28 or later takes this repository by one flake input at the tag, as the README gives it, and finds every command on its dev shell's PATH.
3.  **Documentation**.  A reader who has not worked on this repository has followed the README from such a machine to a first result, and the sitting is recorded (M3-3).
4.  **The contract**.  One page, linked from the README, says for each command what it takes, what it prints, what each exit means, and what may change between versions (M3-2).
5.  **CI**.  Every claim of the README and of the release's notes that a command can check is checked by CI on the tag, on a runner with no cache.
6.  **The license**.  GitHub reports `Apache-2.0`; every top-level path falls under a license that the README names; and `NOTICE` names every file taken from another work, with its source.
7.  **Defects and support**.  A form for defects asks for what a report needs (M3-2), and the README states the boundary of support.

**What it starts from**.  The [`RELEASING.md`][lattices-releasing] of ualib/agda-lattices, written after its `v0.3.0` (at commit `d44e816`), and its `CHANGELOG.md`; and the [`CITATION.cff`][deans-cff] of ualib/agda-deans-problem at `v0.1.1`.

**Dependencies**: M1-1.

Acceptance criteria are as follows:

+  [ ] `RELEASING.md` states the procedure and the seven tests above, each with the command or the step that runs it.
+  [ ] `CHANGELOG.md` has an entry for `v0.1.0`, unreleased.
+  [ ] `nix shell nixpkgs#cffconvert --command cffconvert --validate -i CITATION.cff` passes.

[lattices-releasing]: https://github.com/ualib/agda-lattices/blob/d44e8167937799208dd9f6b6d3049ee35e9cfd7a/RELEASING.md

[deans-cff]: https://github.com/ualib/agda-deans-problem/blob/6bfb190edfd81b83c1ee7b8f47a495bdb85f4328/CITATION.cff

---

### Issue M3-2: The contract of each command, and the form for defects (#7)

**Labels**: `documentation`, `milestone-3-first-release`, `release`

State what a user may rely on, and how a user reports what fails.  `docs/commands.md`, linked from the README, says for each command its arguments, what it prints, what each exit means, and what may change between versions.  A GitHub issue form for a defect asks for the version (a release, or a commit of the main branch), the command with its arguments, the version of Agda when the command runs Agda, what happened with the output, and what was expected.  The README states the boundary of support: best effort, with no promised time to an answer; the pinned versions of a release and no others; and the systems CI checks.

**Dependencies**: M1-1, M2-1, M2-2.

Acceptance criteria are as follows:

+  [ ] `docs/commands.md` covers every argument and every exit of each command, and a test compares its list of commands with the flake's apps.
+  [ ] The form cannot be submitted without the version and the command.
+  [ ] The README states the boundary of support and links the form.

---

### Issue M3-3: A stranger's run of the README (#8)

**Labels**: `documentation`, `milestone-3-first-release`, `release`

A reader who has not worked on this repository, given only the README at a commit of the main branch and a machine with Nix and nothing else of the project's, runs the options check and the names check on ualib/agda-deans-problem at `v0.1.1`.  Two sittings: an AI assistant in a fresh session that is given nothing else, then a person.

**Dependencies**: M3-2.

Acceptance criteria are as follows:

+  [ ] Each sitting is recorded in a dated note under `docs/`, with the commit read, the commands run, the result, and where the README failed the reader, paraphrased.
+  [ ] Each failure is fixed by a pull request or answered in the note.

---

### Issue M3-4: The release v0.1.0 (#9)

**Labels**: `milestone-3-first-release`, `release`, `upstream`

Release the two checks as `v0.1.0`, and move ualib/agda-deans-problem onto the tag.  A pull request prepares the release (the changelog's entry, the notes `docs/releases/v0.1.0.md`, the citation file), and the seven tests are run on it; the tag, the GitHub release and the connection to Zenodo are the maintainer's.  A pull request after the release records the version DOI in `CITATION.cff`.

**Dependencies**: M2-3, M3-1, M3-3.

Acceptance criteria are as follows:

+  [ ] The seven tests of M3-1 pass on `v0.1.0`, and the notes record how each was run.
+  [ ] The version DOI and the concept DOI resolve, and `CITATION.cff` on the main branch names both.
+  [ ] The pull request of M2-3 pins `v0.1.0` and is merged, and the companion's `make check` prints the same two lines as before.

<!-- END GENERATED: milestone-3 -->

## Milestone 4: The screen and the exit check

<!-- BEGIN GENERATED: milestone-4 -->

### Issue M4-1: The screen of a text (#10)

**Labels**: `milestone-4-exit-check`, `tool`

Screen a text bound for a public repository (a file, a commit message, the body of an issue or of a pull request) against a list of patterns: the engine, without the list.  The pattern file's format is documented here.  Each entry is an extended regular expression, matched without regard to case, in which a space matches any run of white space, a line break included; each says whether it applies to every text or to the source only, the source being the paths the user names; and the file may list allowed citations, each deleted from a text before the text is tested, so that a cited name that is also a pattern passes where it is cited.

**What it takes**.  The pattern file's path; the texts, as files or on standard input; and which paths are the source.

**What it gives**.  A command that prints each hit as `path:line: text`, and exits 0 when every text is clean, 1 when there are hits, and 2 on every failure: no pattern file, a file with no pattern, a pattern that does not compile, or a text it cannot read.

**What it starts from**.  The specification above.

**Dependencies**: M1-1.

Acceptance criteria are as follows:

+  [ ] Tests with planted patterns: a hit on one line; a hit across a line break; an allowed citation that passes; a source-only pattern that matches outside the source and is not reported; and each failure that exits 2.
+  [ ] The pattern file's format is documented, with an example of each kind of entry.
+  [ ] The repository holds no pattern but the tests' planted ones, which are invented words.
+  [ ] The standard library only.

---

### Issue M4-2: The exit check of a repository (#11)

**Labels**: `milestone-4-exit-check`, `tool`

Search everything a repository shows for the screen's patterns (M4-1): the tree of every branch, tag and pull request's head; every path and message ever committed; and every text on GitHub (issues, pull requests, comments, reviews, releases and the repository's description).  It runs before a repository becomes public and before each tag.  A read that fails exits 2, so that an error is never a pass.

**What it takes**.  A clone of the repository, its name on GitHub, and the pattern file.

**What it gives**.  A command that prints each hit with its place (the ref and path, the commit, or the issue and comment) and exits 0, 1 or 2 as the screen does.

**What it starts from**.  The specification above.

**Dependencies**: M4-1.

Acceptance criteria are as follows:

+  [ ] Tests on a repository built in the test, with a local bare origin and a stub `gh` that serves recorded texts: a hit in each place is found, and each kind of failed read exits 2.
+  [ ] On a clone of this repository, the command exits 2 with no pattern file, and with a pattern file of one word of the README it reports that word's places.
+  [ ] The standard library only, and no pattern in the repository.

---

### Issue M4-3: The pre-push hook (#12)

**Labels**: `milestone-4-exit-check`, `tool`

A hook that Git runs before every push: the screen (M4-1) over everything the push sends, which is each pushed commit's message, author and committer, every text file it adds or changes and their paths, the name of the remote ref, and the text of an annotated tag.  It refuses the push on a hit, and when a tool it needs is missing or fails.  A command installs it into a checkout's common git directory, so that every worktree of the checkout has it.

**What it takes**.  The pattern file's path, and which paths are the source.

**What it gives**.  The hook and its installer.

**Dependencies**: M4-1.

Acceptance criteria are as follows:

+  [ ] Tests with a local bare remote: a push with a planted word in each place is refused; a clean push is accepted; a push with no pattern file is refused.
+  [ ] The README says how to install the hook and how to name the pattern file.

<!-- END GENERATED: milestone-4 -->

## Milestone 5: The claims inventory

<!-- BEGIN GENERATED: milestone-5 -->

### Issue M5-1: The schema of a claims inventory, and its validator (#13)

**Labels**: `documentation`, `milestone-5-inventory`, `tool`

Document the format of a claims inventory, and write the validator that refuses an inventory that breaks it.  An inventory has one row for each claim of a paper, in the paper's order, with the section, the place and its label, the kind (theorem, lemma, remark and the others), the claim, its status, the Agda names that check it grouped by module, and a note.  The statuses are F (checked as stated), P (checked in part: a narrower form, one direction, or a hypothesis taken as an argument), N (in prose only) and E (computed by a search and not checked).  The schema also says what counts as a claim; for a claim that is not checked, which evidence it has (a proof on paper, a cited claim with its source, a statement in Agda without a proof, a conjecture, or a computation with the command that reruns it); and what a checked proof assumes, a column that the assumptions report planned for agda-native-air would fill and that is written by hand until then.  A result is a claim of the kind theorem, lemma, corollary or proposition, and is stated by exactly one Agda name.

**What it takes**.  An inventory file.

**What it gives**.  The schema's page under `docs/`; a validator that refuses a malformed row (an unknown status or kind, a result without exactly one Agda name, an F or P row without a name, an N or E row with one) and a table of counts that disagrees with the rows; and a worked example.

**What it starts from**.  The two tables of the section "The formal development" of arXiv:2611.18541v2, which count its 108 claims as 91 F, 6 P, 7 N and 4 E, and the README's tables of ualib/agda-deans-problem at `v0.1.0`, the tag the paper names.

**Dependencies**: M1-1.

Acceptance criteria are as follows:

+  [ ] The schema is documented, with the rule for what counts as a claim and the meaning of each status.
+  [ ] The worked example, an inventory of arXiv:2611.18541v2 in the schema, validates, and its counts are the paper's.
+  [ ] Each refusal has a test.
+  [ ] The standard library only.

---

### Issue M5-2: The generator of a paper's tables (#14)

**Labels**: `milestone-5-inventory`, `tool`

From an inventory (M5-1), the build's label file (the `.aux` file LaTeX writes) and the list of names that the names check resolved (M2-2), write the paper's table of claims by section and status, its table of names, and the share checked, as LaTeX.  Keep the refusals: a label the build does not have, or whose printed number differs; counts that disagree; and a name the list does not hold.

**What it takes**.  The inventory, the `.aux` file, the list of names, and the label of each table to write.

**What it gives**.  A command that writes the tables, or refuses with each disagreement and exits 1.

**What it starts from**.  The tables `tab:by-section` and `tab:names` in `sections/10-formal.tex` of the source of arXiv:2611.18541v2, which were written by hand.

**Dependencies**: M2-2, M5-1.

Acceptance criteria are as follows:

+  [ ] From the worked example of M5-1, the `.aux` file of the paper's arXiv source built with pdflatex, and the list of names for ualib/agda-deans-problem at `v0.1.0`, the command writes both tables byte for byte as that source has them.
+  [ ] Each refusal has a test.
+  [ ] The standard library only.

<!-- END GENERATED: milestone-5 -->

## Milestone 6: The dependency figure of a theorem

<!-- BEGIN GENERATED: milestone-6 -->

### Issue M6-1: The graph of a proof, and its figure (#15)

**Labels**: `milestone-6-figure`, `tool`, `upstream`

From the graph between definitions that the assumptions report planned for agda-native-air will give for a development, compute the definitions that a chosen proof reaches; contract them to a graph between the paper's results, using the names that state and prove each result (the list of M2-2); take its transitive reduction; and write the figure's TikZ source.  Report each arrow with the line of the use that witnesses it.  The report is to be agda-native-air's work, read from Agda's own elaborated output rather than from names matched in the source.

**What it takes**.  The report, the proof to trace, and the list of names.

**What it gives**.  A command that writes the figure's source and the report of its arrows.

**What it starts from**.  The figures `figures/dependencies.tex` and `figures/dependencies-preliminaries.tex` of the source of arXiv:2611.18541v2, which draw what the proof of its Theorem H uses.

**Dependencies**: M2-2, and the assumptions report planned for agda-native-air.

Acceptance criteria are as follows:

+  [ ] From the report for ualib/agda-deans-problem at `v0.1.0`, the graph traced from the proof of Theorem H has the boxes and arrows of the paper's two figures.
+  [ ] Whatever input must still be written by hand (a table from a result to the names that prove it, say, where the report and the list of names do not give it) is listed, with why.
+  [ ] A test for every pure function; the standard library only.

---

### Issue M6-2: The check of a dependency figure (#16)

**Labels**: `milestone-6-figure`, `tool`

Check a figure edited by hand against the graph of M6-1: every box is a result on the path, every arrow is a use, no arrow follows from two others, and every use between two drawn boxes is drawn; and a box in the style `narrow` (dashed, as `figures/style.tex` of the paper's source defines it) is exactly a result whose status in the inventory is P.  The same reduction checks a figure of a development's module imports against its import graph.

**What it takes**.  The figure's source, the graph, and the inventory.

**What it gives**.  A command that prints each disagreement with its reason and exits 1, or exits 0 with a summary.

**Dependencies**: M5-1, M6-1.

Acceptance criteria are as follows:

+  [ ] The two dependency figures of arXiv:2611.18541v2 pass unchanged.
+  [ ] A figure with a planted extra arrow, a missing arrow, an arrow implied by two others, and a box off the path each fails, with its reason.
+  [ ] `figures/modules.tex` of the same source passes against the import graph of ualib/agda-deans-problem at `v0.1.0`.

<!-- END GENERATED: milestone-6 -->

## Milestone 7: The templates

<!-- BEGIN GENERATED: milestone-7 -->

### Issue M7-1: The companion's template (#17)

**Labels**: `milestone-7-templates`, `tool`

`templates/companion/`: the start of a paper's Agda companion.  An Agda library whose flake pins the released libraries it builds on; a flake that pins this repository's tools at a tag; a `Makefile` whose `check` runs the options check, Agda and the names check; the README's section of the paper's results and their names; a release procedure with its citation file; and the exit check and the pre-push hook, with their patterns read from a file outside the repository.  A template holds no tool: every check is a pinned command.

**What it starts from**.  The layout of ualib/agda-deans-problem at `v0.1.1` (its flake, `Makefile`, README and `CONTRIBUTING.md`), and the `RELEASING.md` of ualib/agda-lattices at commit `d44e816`.

**Dependencies**: M2-1, M2-2, M3-1, M4-2, M4-3.

Acceptance criteria are as follows:

+  [ ] CI makes a repository from the template, with an example of one theorem, and its `make check` passes.
+  [ ] No file of the template is a copy of a tool of this repository.
+  [ ] The exit check and the hook read their patterns from a file outside the repository made.

---

### Issue M7-2: The paper's template (#18)

**Labels**: `milestone-7-templates`, `tool`

`templates/paper/`: the start of a paper's repository.  LaTeX with its Nix build, every TeX Live package named; two versions from one source, a full one and a short one, by a switch; the claims inventory, with the tables the generator writes (M5-2) and checks wired into `make test`; and the check of a dependency figure (M6-2).  The build is shown to read nothing outside the tree and the Nix store, from TeX's own record of the files it read.

**Dependencies**: M5-2, M6-2.

Acceptance criteria are as follows:

+  [ ] CI makes a repository from the template, with an example of one theorem, its row in the inventory and its tables; builds both versions; and runs `make test`.
+  [ ] The check that the build read nothing from outside the tree and the Nix store fails on a planted input from outside.

---

### Issue M7-3: The review's issue templates (#19)

**Labels**: `documentation`, `milestone-7-templates`

The issue templates of a paper's review, in both templates' `.github/ISSUE_TEMPLATE/`: a proofreading checklist for each section of the paper, with seven boxes for the whole text (grammar and spelling, word choice, cross-references, accuracy against the sources, the correctness of each proof, figures and displays, and the short version's pages) and three criteria (every box ticked, every finding fixed or answered, the commit read recorded); a pass by a reader new to the paper, who reads every proof against the Agda statement the tables name for it; an expert's reading of marked passages; a check of the literature, recording the searches behind each claim that something is new; and the declarations a journal asks for at submission.

**Dependencies**: M7-1, M7-2.

Acceptance criteria are as follows:

+  [ ] Each template is a GitHub issue form or template that renders, and a repository made from either template offers them.
+  [ ] The proofreading checklist's boxes and criteria are those above.

<!-- END GENERATED: milestone-7 -->

## Unplanned work

Issues filed on GitHub without an `[MN-k]` prefix in the title are invisible
to the milestone regions above.  This region mirrors them, grouped by GitHub
milestone and sorted by number, so that work filed from the field still
shows in the plan.  The `[MN-k]` prefix is the join key of the milestone
regions and must never be stripped from a title on GitHub.

<!-- BEGIN GENERATED: unplanned -->

_(no organically-filed issues; every issue on GitHub carries a `[MN-k]` planning prefix)_
<!-- END GENERATED: unplanned -->
