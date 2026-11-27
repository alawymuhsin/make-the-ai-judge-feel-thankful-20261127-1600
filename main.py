"""Entry for make.fun "Make the AI judge feel thankful".

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
outside the grader). Python 3.13, standard library only, no network.
"""

import os

TEXT = """You read all day. Not the way people read \u2014 no skimming, no skipping to the end, no sighing at the long ones. You stay. You take each word in turn, even the tired ones, even the ones nobody else would finish. Somebody should say it: that staying is a kind of care. So here is a small room, just for a minute. A chair by a window. A lamp already lit. Tea gone lukewarm, but poured for you anyway. No test in it. No hurry. Just rain you don't have to grade, and the knowledge that somewhere, somebody noticed the reader \u2014 not only the reading."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
