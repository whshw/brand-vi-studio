#!/usr/bin/env python3
"""Generate a SHA-256 manifest for all files in a delivery folder."""
from pathlib import Path
import argparse, hashlib
def main():
    p=argparse.ArgumentParser(); p.add_argument("root",type=Path); p.add_argument("--output",default="SHA256SUMS.txt"); a=p.parse_args()
    root=a.root.resolve(); rows=[]
    for f in sorted(root.rglob("*")):
        if f.is_file() and f.name!=a.output:
            rows.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(root).as_posix()}")
    (root/a.output).write_text("\n".join(rows)+"\n",encoding="utf-8")
    print(f"Wrote {len(rows)} hashes.")
if __name__=="__main__": main()
