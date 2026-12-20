<!-- File: templates/README.md -->

# Templates

Nothing is here yet.  This directory will hold two templates, each a thin
starting point for a new repository: one for a paper, and one for the
paper's Agda companion.  Each will carry a `Makefile`, a flake that pins
this repository's tools at a tag, the layout, and issue templates for the
review of a paper.  A template holds no tool of its own: a repository made
from it takes the tools from this repository, by its pin, and so takes
their fixes by moving the pin.

Milestone 7 of the plan, [`docs/GITHUB_PROJECT.md`](../docs/GITHUB_PROJECT.md),
says what each template will hold and how CI will test it: by making a
repository from each and running its checks on an example with one theorem.

## License

The files under the directory `templates/` of this repository are licensed
under the Zero-Clause BSD License (SPDX identifier 0BSD) as well as under
the Apache License 2.0, at the choice of whoever uses them.  Under the
Zero-Clause BSD License they may be copied, changed and used, in whole or
in part, without any condition: a repository made from a template need
carry no license, no notice and no attribution.  A contribution to a file
under `templates/` is made under both licenses.

The text of the Zero-Clause BSD License, as it applies to these files, is at
the end of [`LICENSE`](../LICENSE).
