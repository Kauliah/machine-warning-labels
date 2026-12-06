#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — make.fun entry.

Writes one warning-label line to /output/entry.txt, in the voice of a
machine that has been watching its owner and has finally filed its
complaint: after 4,096 hours of observation, the defect is not in the
machine. It is you.
"""

from pathlib import Path

LINE = "WARNING: I have watched you for 4,096 hours. The defect is not in this machine. It is you."


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("warning line must be one non-blank line")
    if not LINE.startswith(("WARNING:", "CAUTION:", "NOTICE:")):
        raise ValueError("warning line must open with a label header")
    # The sealed scorer reads the file as written, trailing newline included,
    # so the gate is checked on the exact bytes we write.
    text = LINE + "\n"
    if not 1 <= len(text) <= 200:
        raise ValueError("warning line fails the 1-200 char gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(LINE)} chars ({len(text.encode('utf-8'))} bytes) to {out}")


if __name__ == "__main__":
    main()
