#!/usr/bin/env python3
"""A printer excuse one-liner entry for make.fun.

Writes one short, funny excuse for the printer dying right at the
deadline to entry.txt. Deterministic: the same line on every run,
no network, no randomness, no input read.

Output directory rule (the sandbox mounts the repository read-only, so the
program must never write next to itself): use MAKEFUN_OUTPUT_DIR when it is
set, else OUTPUT_DIR, else /output when that directory exists; only when
none of those apply (local validation) write beside this script.
"""

import os

EXCUSE = (
    # The printer is not broken, it is dramatic: it did half the job,
    # then collapsed at the sight of the deadline. The Victorian-lady
    # faint is the surprise — a machine having a melodramatic swoon —
    # and "still out cold" lands the excuse as one spoken line, as if
    # blurted out while staring at the machine. Tightened on the second
    # pass: "saw the deadline" reads faster than "looked at my deadline",
    # and the extra "and" before the closer gives the punchline a beat.
    "The printer saw the deadline, printed half a page, then "
    "fainted like a Victorian lady — and it's still out cold."
)


def output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    text = EXCUSE
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    # The grader reads outputs as another user: leave the file world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
