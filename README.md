# ML research starter

Starter for a reproducible ML research project following best practices. A new project gets:

- [uv](https://docs.astral.sh/uv/), an exact Python version and a lock file;
- one package with a folder per step and settings in `config.py`;
- inputs pinned by URL and SHA-256, downloaded by `make data`;
- `make reproduce`, which recomputes every file in `results/` and compares it byte for byte;
- the [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html), checked by ruff;
- tests that block the network, and CI on Ubuntu, macOS and Windows;
- a license for the code and docs (MIT, Apache-2.0 or BSD-3-Clause), one for `results/` (CC BY 4.0 or CC0), and
  `CITATION.cff`;
- `AGENTS.md`, rules for AI coding agents, and `docs/overview.md`, a study plan fixed before any result.

## Start a project

Needs [uv](https://docs.astral.sh/uv/getting-started/installation/) and git 2.28 or newer.
[Copier](https://copier.readthedocs.io/) asks a few questions and prints the next steps:

```bash
uvx copier copy gh:IvanDobrovolsky/ml-research-starter my-project
```

From a clone, use its absolute path: `uvx copier copy "$PWD/ml-research-starter" my-project`. A downloaded ZIP works
too, but `copier update` fails in a project made from it.

## Update a project

Commit the project's work, then:

```bash
uvx copier update
```

Resolve any conflicts `git status` lists, run `uv sync`, `make check` and `make reproduce`, and commit, `uv.lock`
included.

## Work on the starter

Render the working tree, uncommitted changes included, and check the result:

```bash
rm -rf ../starter-demo
uvx copier copy --defaults --vcs-ref HEAD --data project_name="Demo study" . ../starter-demo
(cd ../starter-demo && uv sync && make check && make reproduce)
```

The package question refuses the names in `reserved_names.yml`. After changing the template, or when CI finds the list
stale after a dependency release, write it again from that render:

```bash
uv run --project ../starter-demo python reserved_names.py ../starter-demo
```

Tag each release (`git tag v0.2.0 && git push --tags`); Copier uses the latest tag.

## License

MIT No Attribution: projects made from the starter need not keep its notice.
