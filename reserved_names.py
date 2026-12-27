"""Write reserved_names.yml, the names a new project's package may not take, from a synced default render."""

import ast
import builtins
import importlib.metadata
import keyword
import logging
import re
import sys
import textwrap
import tomllib
from pathlib import Path

logger = logging.getLogger(__name__)

# Standard-library modules that some of Python 3.10 to 3.14 have and others lack: from sys.stdlib_module_names of
# 3.12, 3.13 and 3.14 and, for 3.10 and 3.11, typeshed's stdlib/VERSIONS. Run this script on 3.12 or newer.
CHANGED_STDLIB = (
    "aifc", "annotationlib", "asynchat", "asyncore", "audioop", "binhex", "cgi", "cgitb", "chunk", "compression",
    "crypt", "distutils", "imghdr", "imp", "lib2to3", "mailcap", "msilib", "nis", "nntplib", "ossaudiodev", "pipes",
    "smtpd", "sndhdr", "spwd", "sunau", "telnetlib", "uu", "xdrlib",
)  # fmt: skip
# The standard library's test modules, which sys.stdlib_module_names leaves out.
TEST_STDLIB = ("test", "xxlimited", "xxlimited_35", "xxsubtype")
PACKAGE = re.compile(r"[a-z]([a-z0-9_]{0,28}[a-z0-9])?")
HEADER = """\
# The names a new project's package may not take: Python's keywords, built-ins and standard-library modules (3.10 to
# 3.14), the packages a default project installs and their modules, and its folders, modules and the names in its code.
# Written by reserved_names.py; copier.yml includes it.
"""


def python_names() -> set[str]:
    """Return Python's keywords, built-ins and standard-library modules of 3.10 to 3.14."""
    return {*keyword.kwlist, *dir(builtins), *sys.stdlib_module_names, *CHANGED_STDLIB, *TEST_STDLIB}


def installed_names(project: Path) -> set[str]:
    """Return the packages in the project's lock file and the top-level modules installed in this environment."""
    lock = tomllib.loads((project / "uv.lock").read_text(encoding="utf-8"))
    return {p["name"].replace("-", "_") for p in lock["package"]} | set(importlib.metadata.packages_distributions())


def names_in(tree: ast.Module) -> set[str]:
    """Return the names a module binds or reads: variables, arguments, functions, classes and imports."""
    names = set()
    for node in ast.walk(tree):
        match node:
            case ast.Name(id=name) | ast.arg(arg=name) | ast.FunctionDef(name=name) | ast.ClassDef(name=name):
                names.add(name)
            case ast.alias(name=name, asname=asname):
                names |= {name.partition(".")[0], asname or ""}
            case ast.ImportFrom(module=module):
                names.add((module or "").partition(".")[0])
    return names


def project_names(project: Path, package: str) -> set[str]:
    """Return the project's top-level and git-ignored folders, its Python modules and the names in its code."""
    code = [*(project / package).rglob("*.py"), *(project / "tests").rglob("*.py")]
    ignored = (project / ".gitignore").read_text(encoding="utf-8").split()
    folders = {p.name for p in project.iterdir() if p.is_dir()} | {x.rstrip("/") for x in ignored}
    names = folders | {p.stem for p in code}
    for path in code:
        names |= names_in(ast.parse(path.read_text(encoding="utf-8")))
    return names


def main() -> None:
    """Write reserved_names.yml next to this script, from the project given as the first argument."""
    project = Path(sys.argv[1])
    package = next(p.parent.name for p in project.glob("*/__init__.py"))
    names = python_names() | installed_names(project) | project_names(project, package)
    reserved = sorted(n for n in names - {package} if PACKAGE.fullmatch(n))
    listed = textwrap.fill(", ".join(reserved), 116, initial_indent="    ", subsequent_indent="    ")
    question = f"reserved_names:\n  type: yaml\n  when: false\n  default: [\n{listed}\n  ]\n"
    out = Path(__file__).with_name("reserved_names.yml")
    out.write_text(HEADER + question, encoding="utf-8")
    logger.info("wrote %s: %d names", out.name, len(reserved))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    main()
