import io
from pathlib import Path

from PIL import Image

from thumb_image_recovery.application.use_cases import build_output_name
from thumb_image_recovery.domain.models import RecoveryResult


def recover_image(path: Path, output_dir: Path) -> RecoveryResult:
    output_dir.mkdir(parents=True, exist_ok=True)
    raw = path.read_bytes()
    try:
        image = Image.open(io.BytesIO(raw))
        image.load()
        output_path = output_dir / build_output_name(path)
        image.save(output_path, format="JPEG")
        return RecoveryResult(source_path=path, output_path=output_path, recovered=True)
    except Exception as exc:
        return RecoveryResult(source_path=path, output_path=None, recovered=False, reason=str(exc))

