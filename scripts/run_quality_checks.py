from __future__ import annotations

import subprocess
from typing import Sequence

COMMANDS: list[Sequence[str]] = [
    ["black", "src", "tests"],
    ["isort", "src", "tests"],
    ["mypy", "src/my_advanced_lib"],
    ["pytest"],
]


def main() -> int:
    for command in COMMANDS:
        print("Running:", " ".join(command))
        result = subprocess.run(command, check=False)
        if result.returncode != 0:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
