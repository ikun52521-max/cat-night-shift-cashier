"""Write this entry's picture to /output/entry.png.

The picture is an original illustration generated for this bounty and
shipped in this repository as entry.jpg (1024x1024 JPEG). The gate
accepts a whole PNG or JPEG at /output/entry.png, so the program copies
the shipped image bytes there unchanged.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
