from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class RecoveryResult:
    source_path: Path
    output_path: Path | None
    recovered: bool
    reason: str = ""

