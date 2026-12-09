"""Late again: the one-line excuse.

Writes the excuse to entry.txt in the grader's output directory.
Gate: UTF-8, 1-140 characters, one sentence.
"""

import os
import tempfile

LINE = (
    "The elevator held me hostage between the third and fourth floors "
    "for twenty minutes, and frankly, it had some good points."
)

MIN_CHARS = 1
MAX_CHARS = 140


def _out_dir():
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return wanted.strip() or "/output"


def _save(text, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return path


def main():
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"excuse fails the 1-140 char gate ({len(LINE)} chars)")
    if "\n" in LINE or LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("excuse must be a single sentence")
    print(_save(LINE, _out_dir()))


if __name__ == "__main__":
    main()
