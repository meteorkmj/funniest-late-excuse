"""The Funniest One-Line Excuse for Being Late (make.fun entry).

Writes one late line (127/140 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

# The classic loop: leave on time, go back for the thing, forget the thing.
ENTRY = "Sorry I'm late — I left on time, remembered the thing I'd forgotten, went back for it, and stood in the kitchen forgetting why."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
