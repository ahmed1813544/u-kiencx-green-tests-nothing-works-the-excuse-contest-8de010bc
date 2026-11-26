"""Green Tests, Nothing Works: The Excuse Contest.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
one line, the excuse an AI agent gives for why its unit tests are all
green while nothing works. Standard library only, deterministic.
"""

import os

EXCUSE = (
    "All 214 tests pass \u2014 they only test the loading screen, "
    "and the loading screen has never failed to load."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit(
            "entry line must be 1-140 characters, got %d" % len(EXCUSE)
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
