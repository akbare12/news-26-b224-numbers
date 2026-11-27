#!/usr/bin/env python3
"""news-image-20261126 entry b224 (cosmicshark) — output stage (STDLIB ONLY).

The front page is rendered at build time by gen.py (Pillow) into entry.png next
to this file. This module is the ONLY code the grader runs, and the grader image
has no third-party packages installed, so it must import nothing beyond the
Python standard library: os and shutil are all it needs. It copies entry.png
into the directory named by the MAKEFUN_OUTPUT_DIR environment variable (or
"out" when the variable is unset) and makes the copy world-readable (mode
0644) so the scorer, which runs as a different user, can read it.

Deliberately NOT used here, because each of them broke a previous entry's
run_completes check: tempfile.mkstemp() + os.replace() (mkstemp creates the
file mode 0600, unreadable by the scorer), os.chmod() on any directory, and
any import outside the standard library (PIL / numpy are not installed in the
grader image and raise ModuleNotFoundError). The copy is a single direct
shutil.copyfile() call followed by os.chmod(dst, 0o644) on the file only.
"""
import os
import shutil

# The rendered front page lives next to this file in the entry repository.
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)  # creates the output dir only, never chmods it
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    print("wrote", dst)


if __name__ == "__main__":
    main()
