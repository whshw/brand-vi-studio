#!/usr/bin/env python3
"""Inspect SVG XML, viewBox, and embedded raster images."""
from pathlib import Path
import argparse, xml.etree.ElementTree as ET, sys
def main():
    p=argparse.ArgumentParser(); p.add_argument("svg",type=Path); f=p.parse_args().svg
    try: root=ET.parse(f).getroot()
    except Exception as e: print("ERROR: invalid SVG:",e); return 1
    images=[x for x in root.iter() if x.tag.split("}")[-1]=="image"]
    print("viewBox:",root.attrib.get("viewBox","MISSING"))
    print("embedded image elements:",len(images))
    if images: print("WARNING: inspect raster embeds; a logo master should normally be true vector geometry.")
    return 0
if __name__=="__main__": sys.exit(main())
