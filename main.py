"""Copy the alarm clock's resignation letter to the output directory.

Reads entry.txt beside this file, checks the competition gate
(UTF-8 text, 1 to 199 characters, not only whitespace), then writes
those exact bytes straight to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; no network, no secrets, no temp files.
"""

import hashlib
import os
import sys

MAX_CHARS = 199


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")

    try:
        with open(source, "rb") as handle:
            raw = handle.read()
    except OSError as exc:
        fail("cannot read entry.txt: " + str(exc))

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        fail("entry.txt is not valid UTF-8")

    if not 1 <= len(text) <= MAX_CHARS:
        fail("entry must be 1 to 199 characters, got %d" % len(text))
    if not text.strip():
        fail("entry must not be only whitespace")

    if os.path.exists(target):
        try:
            if os.path.samefile(source, target):
                fail("source and destination are the same file")
        except OSError:
            pass

    os.makedirs(out_dir, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(raw)

    with open(target, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(raw).hexdigest():
        fail("written entry does not match entry.txt")

    print("wrote %d characters to %s" % (len(text), target))


if __name__ == "__main__":
    main()
