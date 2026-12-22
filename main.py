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
    with open(source, "rb") as fh:
        header = fh.read(2)
    if header != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG")
    if os.path.getsize(source) > 1_048_576:
        raise ValueError("entry.jpg exceeds the 1 MiB gate")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
