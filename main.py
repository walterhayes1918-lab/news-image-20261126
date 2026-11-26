"""Entry for make.fun bounty news-image-20261126.

"Sum up 26 November's world news in one image."

The entry is a single 1024x1024 newspaper front page, "The World in
One Page", covering Thursday 26 November 2026. The bounty carries a
$100 prize pool across 50 places and closes on 2026-11-28 00:00 UTC
(08:00 CST).

This program copies the front-page image, entry.png, which sits next
to this file in the repository, into the make.fun output directory.
The copy is byte for byte; nothing in the image is changed. It uses
only the Python standard library, makes no network calls, and reads
no clock or random source, so repeated runs produce identical output.
"""

import os
import shutil

IMAGE_NAME = "entry.png"


def main():
    """Copy entry.png to the output directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    destination = os.path.join(output_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
