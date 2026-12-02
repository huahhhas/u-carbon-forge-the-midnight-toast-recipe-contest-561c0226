#!/usr/bin/env python3
"""Midnight Honey-Chilli Crunch Toast.

Writes one short toast recipe to <OUTPUT_DIR>/entry.txt and prints it.
Deterministic, standard library only.
"""

import os

ENTRY = (
    "Midnight Honey-Chilli Crunch Toast. One thick slice of white bread, "
    "toasted until golden. Spread with salted butter, drizzle with honey, "
    "scatter a pinch of chilli flakes, finish with flaky salt. The butter "
    "melts into the crumb, the honey turns sticky and warm, the chilli wakes "
    "everything up. Two minutes, no pan, eaten standing over the sink."
)


def main() -> None:
    # The grader runs with /output; local runs can point OUTPUT_DIR elsewhere.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
