#!/usr/bin/env python3
"""The toaster explains itself: setting 7, a shower, and 'lightly golden'.

One line of English in the toaster's first-person voice, no quotation marks
around the whole line, no title, no explanation. Writes /output/entry.txt
(MAKEFUN_OUTPUT_DIR overrides for QA) and asserts the spec gates: UTF-8,
1-160 characters, exactly one line.
"""
import os

LINE = (
    "I burned it because you set me to 7, drifted off for a shower, "
    "called that 'lightly golden' — I am a toaster, not your unpaid smoke "
    "alarm with a crumb tray."
)
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"{len(LINE)} chars, cap is {MAX_CHARS}"
    assert "\n" not in LINE and LINE.strip() == LINE
    assert not LINE.startswith(('"', "'")), "no quotation marks around the line"
    assert LINE.startswith("I "), "first-person toaster voice"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path}: {len(LINE)} of {MAX_CHARS} chars, 1 line")
    print(LINE)


if __name__ == "__main__":
    main()
