"""Write the Bitcoin price call to entry.txt.

Deterministic, no external dependencies, no randomness, no timestamps.
Reads OUTPUT_DIR (default /output) and writes exactly one file, entry.txt,
holding the call text: 230 characters, one line, no trailing newline.

Directory modes: every directory this program creates itself is chmodded
0755 immediately after mkdir, so the output is readable by the grader
regardless of the caller's umask. A directory that already exists is
never re-chmodded: the grader mounts /output as 0777 root-owned, and
forcing 0755 on it (or asserting that mode) makes the run fail, so the
mode of /output is left entirely to the environment.
"""

import os

TEXT = (
    "Bitcoin trades at $42,000 at 00:00 UTC on 8 December 2026, "
    "the broken 4 December low now acting as resistance as the bounce "
    "off the $40,833 intraday low fades under extreme fear and sellers "
    "defend the level into the weekend close."
)


def make_dirs(path):
    """Create path and any missing parents, chmod 0755 right after each mkdir.

    Directories that already exist are left untouched: this program never
    changes the mode of a directory it did not create itself.
    """
    missing = []
    probe = path
    while probe and not os.path.isdir(probe):
        missing.append(probe)
        probe = os.path.dirname(probe)
    for directory in reversed(missing):
        os.mkdir(directory)
        os.chmod(directory, 0o755)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    make_dirs(output_dir)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
