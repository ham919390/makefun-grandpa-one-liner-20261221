#!/usr/bin/env python3
"""Write one grandpa-text one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

# Revised: grandpa distrusts the smart speaker, still delivers the
# weather report nobody asked for, and signs off from his iPad.
LINE = (
    "I don't trust that Alexa. Asked her the weather and she answered "
    "too fast. Nobody honest answers that fast. Anyway, 62 and sunny "
    "here. Love, Grandpa. Sent from my iPad"
)

LIMIT = 200


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit is {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
