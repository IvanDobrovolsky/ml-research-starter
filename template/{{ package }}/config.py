"""Settings shared by every step: the repo's folders, the pinned inputs and the random seed."""

from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RUNS = ROOT / "runs"
RESULTS = ROOT / "results"
SEED = 42


class Input(NamedTuple):
    """A file downloaded from a URL at a fixed revision and checked by its SHA-256, in lowercase hex."""

    name: str
    url: str
    sha256: str

    @property
    def path(self) -> Path:
        """Return data/<first 12 digits of the SHA-256>/<name>, so that a changed pin is a new file."""
        return DATA / self.sha256[:12] / self.name


INPUTS: tuple[Input, ...] = ()
