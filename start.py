# /// script
# requires-python = ">=3.10"
# dependencies = ["copier>=9.19,<10"]
# ///
"""Make a project from the ML research starter, or update one made from it, then install and check it."""

import logging
import os
import re
import subprocess
import sys
from pathlib import Path

logger = logging.getLogger(__name__)

HERE = Path(__file__).resolve().parent
PUBLISHED = "gh:IvanDobrovolsky/ml-research-starter"
# A copy without git history, such as a ZIP, would make projects that cannot update, so it uses the published starter.
TEMPLATE = str(HERE) if (HERE / ".git").exists() and (HERE / "copier.yml").is_file() else PUBLISHED
UV = os.environ.get("UV", "uv")
# uv run points VIRTUAL_ENV at this script's environment, which uv would warn about inside the project.
ENV = {name: value for name, value in os.environ.items() if name != "VIRTUAL_ENV"}


def run(*command: str, cwd: Path | None = None) -> None:
    """Run a command, and exit with its code if it fails."""
    if code := subprocess.run(command, cwd=cwd, env=ENV).returncode:
        sys.exit(code)


def git(project: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """Run a git command in the project, capturing its output."""
    return subprocess.run(("git", *args), cwd=project, capture_output=True, text=True)


def make_or_update(project: Path, options: list[str]) -> None:
    """Update the project once its answers are committed; otherwise make it, or finish a run that stopped."""
    copier = (sys.executable, "-m", "copier")
    if project.is_dir() and not git(project, "cat-file", "-e", "HEAD:./.copier-answers.yml").returncode:
        run(*copier, "update", "--skip-answered", *options, str(project))
        unmerged = git(project, "diff", "--name-only", "--diff-filter=U").stdout.splitlines()
        rejected = git(project, "ls-files", "--others", "--exclude-standard", "--", "*.rej").stdout.splitlines()
        if unmerged or rejected:
            sys.exit(f"Resolve the conflicts in {', '.join(unmerged + rejected)}, commit, and run this again.")
        return
    if not (project / ".copier-answers.yml").is_file():
        run(*copier, "copy", *options, TEMPLATE, str(project))
        if not project.is_dir():  # Copier's --help, --version or --pretend
            sys.exit(0)
    if git(project, "rev-parse").returncode:
        run("git", "init", "-b", "main", cwd=project)


def check(project: Path) -> None:
    """Install the locked packages, download the inputs, lint, test, and recompute results/ and compare."""
    answers = (project / ".copier-answers.yml").read_text(encoding="utf-8")
    package = re.search(r"^package: '?(\w+)'?$", answers, re.MULTILINE)[1]  # YAML quotes names such as yes or null
    run(UV, "sync", cwd=project)
    for command in (
        f"python -m {package}.data",
        "ruff check .",
        "ruff format --check .",
        "python -m pytest -q -p no:cacheprovider",
        f"python -m {package}.reproduce",
    ):
        run(UV, "run", *command.split(), cwd=project)


def main() -> None:
    """Make or update the project named by the first argument; pass any further arguments to Copier."""
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit("Usage: uv run start.py PROJECT [COPIER OPTIONS]")
    project = Path(sys.argv[1]).resolve()  # Copier cannot update through a path with .. or a symlink in it
    make_or_update(project, sys.argv[2:])
    check(project)
    logger.info("%s passes its checks and reproduces results/. Commit it, uv.lock included.", project.name)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(130)
