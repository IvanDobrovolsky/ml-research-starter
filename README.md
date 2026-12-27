# ML research starter

Starter for a reproducible ML research project following best practices.

## Start

Needs [uv](https://docs.astral.sh/uv/getting-started/installation/) and git 2.28 or newer, on macOS, Linux or Windows:

```bash
uv run https://raw.githubusercontent.com/IvanDobrovolsky/ml-research-starter/main/start.py my-project
```

It asks a few questions, makes `my-project`, installs it, runs its lint and tests, and checks that `results/`
reproduces. Run it again on the project, with its work committed, to update it to the latest starter.

## What a project gets, and why

A result can be rerun only if its Python, packages, inputs and code are all fixed and something checks the output.
Others can build on it only if they can read the code and may reuse it.

| Part | Why |
|---|---|
| [uv](https://docs.astral.sh/uv/): an exact Python version and a lock file | the same Python and packages on every machine |
| inputs pinned by URL and SHA-256 | the same input files, or an error |
| `make reproduce` | recomputes every file in `results/` and fails if one differs |
| one package, a folder per step, settings in `config.py` | each result traces to one step and its settings |
| tests with the network blocked; CI on Ubuntu, macOS and Windows | tests that need no downloads, and a project that runs beyond one laptop |
| the [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html), checked by ruff | code others can read |
| a license for the code and docs (MIT, Apache-2.0 or BSD-3-Clause), one for `results/` (CC BY 4.0 or CC0), `CITATION.cff` | others know what they may reuse and how to cite it |
| a study plan fixed before any result (`docs/overview.md`), and rules for AI coding agents (`AGENTS.md`) | the analysis is not tuned to the results, and AI help keeps to research-integrity rules |
| [Copier](https://copier.readthedocs.io/) | fixes to the starter reach the projects made from it |

## Work on the starter

From a clone, the script uses the clone at its latest tag; `--vcs-ref HEAD` takes the working tree instead,
uncommitted changes included:

```bash
uv run start.py ../demo --vcs-ref HEAD --defaults --data project_name="Demo study"
```

Delete `../demo` before each run: a project made from uncommitted changes cannot update. The package question refuses
the names in `reserved_names.yml`; after changing the template, or when CI finds the list stale, rewrite it from that
project with `uv run --project ../demo python reserved_names.py ../demo`. Push each release with its tag
(`git tag v0.2.0 && git push --tags`): the command takes start.py from main but the template from the latest tag.

## License

MIT No Attribution: projects made from the starter need not keep its notice.
