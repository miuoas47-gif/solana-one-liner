#!/usr/bin/env python3
"""The Solana One-Liner Open — entrypoint.

Writes a single line of copy pitching Solana to /output/entry.txt
(the directory named by MAKEFUN_OUTPUT_DIR, default /output).
Deterministic: the same bytes on every run.
"""
import os

LINE = "On Solana, sending money feels like sending a text \u2014 around the world in a second, for less than a penny."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
