#!/usr/bin/env python3
"""Write one honest warning label for the box of a human being.

The program picks the output folder from its arguments (or /output),
clears that folder without removing it, then writes the label to
entry.txt exactly as written -- no trailing newline -- and makes the
file readable (mode 0644).
"""

import os
import shutil
import sys

WARNING_LABEL = "WARNING: Human inside. Runs on caffeine and deadlines, ignores all other warnings, and will absolutely Google this label's symptoms at 3 a.m."


def output_folder_from(argv):
    """Return the output folder: first argument, or /output by default."""
    return argv[1] if len(argv) > 1 else "/output"


def _clear_item(path):
    """Remove a single file, link or directory inside the output folder."""
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)


def clear_folder(folder):
    """Empty a folder's contents while keeping the folder itself."""
    for name in os.listdir(folder):
        _clear_item(os.path.join(folder, name))


def ready_folder(argv):
    """Create the output folder when missing, empty it, return it."""
    folder = output_folder_from(argv)
    os.makedirs(folder, exist_ok=True)
    clear_folder(folder)
    return folder


def store_label(folder):
    """Write the warning label to entry.txt, no trailing newline."""
    entry_path = os.path.join(folder, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(WARNING_LABEL)
    os.chmod(entry_path, 0o644)


def main():
    folder = ready_folder(sys.argv)
    store_label(folder)


if __name__ == "__main__":
    main()
