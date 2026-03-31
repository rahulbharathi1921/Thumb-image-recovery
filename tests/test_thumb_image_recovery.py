import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from thumb_image_recovery.application.use_cases import build_output_name


class ThumbImageRecoveryTests(unittest.TestCase):
    def test_build_output_name_cleans_filename(self) -> None:
        self.assertEqual(build_output_name(Path("thumb (1).cache")), "thumb_1.jpg")


if __name__ == "__main__":
    unittest.main()
