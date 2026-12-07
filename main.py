#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

Writes one line (<=280 chars) to /output/entry.txt: exactly what the
entrant would spend their last $100 on, and why.

Deterministic, offline, no network. The entry line is baked in as a
constant. ENTRY_OUTPUT_DIR may override the output directory for local
testing; grading always uses /output.
"""

import os

ENTRY_LINE = (
    "I'd spend my last $100 on a new pair of work boots for my father, "
    "because the soles of his old ones have been flapping for two "
    "winters and he still insists they're fine."
)


def main() -> None:
    output_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
