"""make.fun entry: The Funniest Deadline Excuse.

Writes one line (at most 120 characters) to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

ENTRY = "My dog ate my laptop charger, then looked me dead in the eye and ate the deadline too."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
