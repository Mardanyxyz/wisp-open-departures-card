"""Entry program: copy the committed golf card to /output/entry.png.

Standard library only, so the sandbox needs nothing installed. The card
itself is rendered by render.py from the measured byte counts of the
practice programs in holes/.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "card.png")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    size = os.path.getsize(dst)
    assert 0 < size <= 1024 * 1024, "card must fit the 1 MiB gate"
    print(f"wrote {dst}: {size} bytes, gate-clean")


if __name__ == "__main__":
    main()
