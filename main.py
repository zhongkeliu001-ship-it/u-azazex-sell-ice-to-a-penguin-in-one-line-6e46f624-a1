"""Deterministic one-line entry writer.

Writes a single fixed pitch to ``entry.txt`` inside the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).
Standard library only; no network, no randomness, no clock.
"""

import os

ENTRY = (
    "This ice is certified Antarctic-grade, pre-chilled to minus 40, and "
    "fully refundable if it ever melts, which, given your address, is a "
    "warranty I can offer with complete confidence."
)

MAX_CHARS = 199  # Gate limit from RULES.txt: 1 to 199 characters.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = "%s.tmp.%d" % (path, os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    # Read back and verify: valid UTF-8, byte-identical, within the limit.
    # The gate reads this file; nothing else in the repository is executed.
    with open(path, "r", encoding="utf-8") as fh:
        text = fh.read()
    assert text == ENTRY, "entry.txt read-back mismatch"
    assert 1 <= len(text) <= MAX_CHARS, "entry.txt fails the gate length check"


if __name__ == "__main__":
    main()
