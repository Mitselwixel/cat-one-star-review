"""One-Star Review, Written by the Cat.

Writes the entry text (a one-star review in the voice of a house cat,
of its owner's work-from-home setup) to $MAKEFUN_OUTPUT_DIR/entry.txt.

Python standard library only.
"""

import os
import stat
import sys

ENTRY = (
    "One star. Moved my sunbeam for a 'standing desk', types loudly, "
    "and pays me in kibble while calling it exposure."
)


def self_check(text):
    """Validate the entry before writing it out."""
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry length {len(text)} outside 1-1000 chars")
    if any(ord(ch) < 0x20 and ch not in "\n\t" for ch in text):
        raise ValueError("entry contains control characters")
    words = text.split()
    if not (15 <= len(words) <= 25):
        raise ValueError(f"entry has {len(words)} words, expected roughly 20 (15-25)")
    return len(words)


def main(argv=None):
    """Entry point. Takes no command-line arguments; the entry is fixed."""
    if argv is None:
        argv = sys.argv[1:]
    if argv:
        print(f"usage: {sys.argv[0]} (takes no arguments)", file=sys.stderr)
        return 2
    word_count = self_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # chmod the FILE only -- never chmod the output directory itself.
    os.chmod(out_path, 0o644)
    with open(out_path, "r", encoding="utf-8") as f:
        read_back = f.read()
    if read_back != ENTRY:
        raise ValueError("read-back mismatch: output is not byte-identical")
    mode = stat.S_IMODE(os.stat(out_path).st_mode)
    if mode != 0o644:
        raise ValueError(f"unexpected file mode {oct(mode)}, expected 0o644")
    print(f"OK: wrote {len(ENTRY)} chars / {word_count} words to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
