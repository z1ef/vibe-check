#!/usr/bin/env python3
"""Vibe Check — one line naming the vibe my codebase gives off."""

import os

# The entry line: one sentence, first-person voice, concrete detail plus twist.
LINE = "My codebase gives off 2 a.m. food-court energy: 47 TODOs from 2021, a 2,300-line utils_final_FINAL.py, and one dependency pinned to a version abandoned in 2019."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
