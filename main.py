#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Entry: 135 chars / 135 bytes (cap 240). One mechanism: the 6:40 promise
to answer mum's text at lunch, already overtaken by her 9:15 message
that the sister sorted it instead.
"""

import os
import stat

ENTRY = (
    "every morning at 6:40 i tell myself i'll answer mum's text at lunch, "
    "and by 9:15 she's already sent 'never mind, your sister sorted it'"
)


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(output_dir, name)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass


def main():
    assert len(ENTRY) == 135, len(ENTRY)
    assert len(ENTRY.encode("utf-8")) == 135
    assert len(ENTRY) <= 240
    assert "\n" not in ENTRY and ENTRY.count(".") == 0  # one sentence, no second
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)
    print(ENTRY)


if __name__ == "__main__":
    main()
