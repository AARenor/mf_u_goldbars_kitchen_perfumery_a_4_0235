"""Write one short make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Recipe: 10 g oils (blackcurrant 1.2, pear 0.8, iris 1.6, jasmine 1.2, orange blossom 0.9, praline 1.4, vanilla 1.2, patchouli 0.8, tonka 0.9) in 40 g alcohol. Stir, jar, four weeks dark. Patch-test. It will smell cheap for three of them."


def output_directory() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    destination = Path(output_directory())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
