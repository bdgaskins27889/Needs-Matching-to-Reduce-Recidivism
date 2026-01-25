from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Paths:
    root: Path = Path(__file__).resolve().parents[1]
    data: Path = root / "data"
    synthetic: Path = data / "synthetic"
    svori: Path = data / "svori"
    outputs: Path = root / "outputs"

PATHS = Paths()

