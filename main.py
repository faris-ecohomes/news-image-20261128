#!/usr/bin/env python3
"""Entry program for news-image-20261128 (Python 3.13, stdlib only).

Copies the finished poster entry.png beside this file to
$MAKEFUN_OUTPUT_DIR/entry.png. No rendering, no network, no fonts:
the same bytes are written on every run.
"""
import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"),
                os.path.join(out_dir, "entry.png"))
