import os
import runpy
import sys
from pathlib import Path


LEGACY_ROOT = Path(__file__).resolve().parent / "archive" / "legacy-desktop"
LEGACY_ENTRYPOINT = LEGACY_ROOT / "src" / "main.py"


def main() -> None:
    if not LEGACY_ENTRYPOINT.is_file():
        raise FileNotFoundError(f"Legacy desktop entrypoint not found: {LEGACY_ENTRYPOINT}")

    os.chdir(LEGACY_ROOT)
    sys.path.insert(0, str(LEGACY_ROOT))
    runpy.run_module("src.main", run_name="__main__")


if __name__ == "__main__":
    main()
