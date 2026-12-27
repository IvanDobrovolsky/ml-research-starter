# ML research starter

A [Copier](https://copier.readthedocs.io/) template for a reproducible ML research project, built from the setup of
[Audit DPO](https://github.com/IvanDobrovolsky/audit_dpo).

A new project gets:

- [uv](https://docs.astral.sh/uv/) with an exact Python version (`.python-version`) and a lock file;
- one package with a folder per step, settings in `config.py`, logging instead of `print`;
- inputs pinned by URL and SHA-256 in `config.py`, downloaded by `make data`;
- `results/` checked by `make reproduce`, which recomputes every file and compares it byte for byte;
- the [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html), checked by ruff, with at most 500
  lines per file;
- tests that block the network, and CI on Ubuntu, macOS and Windows;
- a license for the code and docs (MIT, Apache-2.0 or BSD-3-Clause), one for `results/` (CC BY 4.0 or CC0) and a
  `CITATION.cff`;
- `AGENTS.md` (read by Claude Code through `CLAUDE.md`): rules for AI coding agents, research integrity included, and
  `docs/ai-use.md` to log their work;
- `docs/overview.md`: a study plan to fix before any result.

## Start a project

Needs [uv](https://docs.astral.sh/uv/getting-started/installation/) and git 2.28 or newer; the make targets need make,
on macOS or Linux (on Windows, the new project's README gives the uv commands).

```bash
uvx copier copy gh:IvanDobrovolsky/ml-research-starter my-project
```

It asks for the title, package name, description, copyright holder, Python version, licenses and year, then:

```bash
cd my-project
git init -b main
uv sync
make check
make reproduce
```

Commit `uv.lock` with the rest.

From a local copy instead, give its absolute path: `uvx copier copy /path/to/ml-research-starter my-project`. From a
git clone, `copier update` works as it is. A release archive does not record where it came from: in the new project's
`.copier-answers.yml`, set `_src_path: gh:IvanDobrovolsky/ml-research-starter` and `_commit:` to the release's tag, `v`
included (such as `v0.2.0`). A download of the main branch has no version; clone the repo instead.

## Update a project

When the starter changes, pull its changes into a project whose work is committed:

```bash
uvx copier update
```

Copier keeps the answers in `.copier-answers.yml` and merges the changes with the project's own. Then resolve any
conflict markers (`git status` lists those files as unmerged), run `uv sync` (it updates `uv.lock` when the update
changed the dependencies or the Python version), `make check` and `make reproduce`, and commit with `uv.lock`.

## Layout of a new project

```text
my-project/
├── my_project/            shared code and settings; one subpackage per step
│   ├── config.py          folders, pinned inputs and seed
│   ├── data.py            downloads the pinned inputs and checks their SHA-256
│   ├── log.py             logging setup
│   ├── reproduce.py       recomputes results/ and compares
│   └── example/           a sample step: config.py and summary.py
├── results/               small final outputs, <step>_<what>
├── tests/                 no network; at most 500 lines per file
├── docs/                  overview.md (study plan), references.bib, ai-use.md
├── data/  runs/           git-ignored: downloads and run outputs
├── AGENTS.md  CLAUDE.md   rules for AI coding agents
├── Makefile               data, check, format, reproduce, one target per script
├── pyproject.toml         uv, ruff and pytest settings
└── LICENSE  CITATION.cff  README.md  .python-version  .github/workflows/check.yml
```

With Apache-2.0, a `NOTICE` file holds the copyright line.

## Work on the starter

Render it with the defaults into a fresh folder and check what it makes. `--vcs-ref HEAD` renders the working tree as
it is, uncommitted and untracked files included, instead of the latest tag:

```bash
rm -rf ../starter-demo
uvx copier copy --defaults --vcs-ref HEAD --data project_name="Demo study" . ../starter-demo
cd ../starter-demo && uv sync && make check && make reproduce
```

The package question refuses the names in `reserved_names.yml`: Python's keywords, built-ins and standard-library
modules, the packages a new project installs, and the folders, modules and names in its code. After changing the
template's code or packages, write the list again from that render, in the starter's folder:

```bash
uv run --project ../starter-demo python reserved_names.py ../starter-demo
```

The CI in `.github/workflows/test.yml` checks two renders (the defaults, and Apache-2.0 with CC0 and a long title) with
make on Ubuntu and macOS and with the uv commands on Windows. On Ubuntu it also checks that the package question
refuses names that would break a project, and that `reserved_names.yml` is current; a new release of a dependency that
adds a package fails that check until the list is written again.

Tag each release (`git tag v0.2.0 && git push --tags`): `copier copy` and `copier update` use the latest tag, and the
latest commit only while the repo has no tag.

## License

MIT No Attribution ([LICENSE](LICENSE)): projects made from the starter need not keep its notice.
