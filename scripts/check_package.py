#!/usr/bin/env python3
"""Check required Brand VI delivery folders and records."""
from pathlib import Path
import argparse, sys
DIRS = ["00_strategy","01_identity/logo","01_identity/color","01_identity/typography","01_identity/supporting-graphics","02_applications/business-card","02_applications/letterhead","02_applications/presentation","02_applications/staff-badge","03_manual/source","03_manual/pdf","04_rights","05_production"]
FILES = ["00_strategy/brand-brief.md","00_strategy/decision-log.md","04_rights/asset-register.csv","04_rights/font-register.csv","04_rights/rights-register.csv","DELIVERY-README.md"]
def main():
    p=argparse.ArgumentParser(); p.add_argument("root",type=Path); root=p.parse_args().root
    missing=[x for x in DIRS if not (root/x).is_dir()]+[x for x in FILES if not (root/x).is_file()]
    if missing:
        print("\n".join("MISSING: "+x for x in missing)); return 1
    print("PASS: structure exists. This does not validate legal rights or print readiness."); return 0
if __name__=="__main__": sys.exit(main())
