import os
import shutil

# The joke lives entirely in entry.txt, so this file stays a plain copier:
# no rendering, no formatting, nothing that could change a single byte.
# A ghost that closes tickets as "cannot reproduce" needs no help from code.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    shutil.copyfile(src, os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
