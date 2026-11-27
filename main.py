"""news-image-20261127-v2 entrypoint (Python 3.13, standard library only).

Copies the pre-rendered front page beside this file to the output
directory as entry.png. The image sums up Friday 27 November 2026:
47 numbered, sourced brief stories, a stat strip, drawn scene panels,
a dotted world map with pins, and a date-check box. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(OUT, "entry.png")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)
