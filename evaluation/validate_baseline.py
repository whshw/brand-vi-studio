#!/usr/bin/env python3
"""Fast structural validation for the lightweight evaluation baseline."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    "evaluation/README.md",
    "evaluation/golden-set-v1.md",
    "evaluation/regression.md",
    "evaluation/project-profile.schema.json",
    "templates/project-profile.json",
    "templates/case-study.md",
    "templates/lesson-learned.md",
    "CHANGELOG.md",
    "SKILL.md",
]
missing = [p for p in required if not (ROOT / p).is_file()]
if missing:
    print("FAIL: missing files:", ", ".join(missing))
    sys.exit(1)

try:
    schema = json.loads((ROOT / "evaluation/project-profile.schema.json").read_text(encoding="utf-8"))
    profile = json.loads((ROOT / "templates/project-profile.json").read_text(encoding="utf-8"))
except json.JSONDecodeError as exc:
    print(f"FAIL: invalid JSON: {exc}")
    sys.exit(1)

case_text = (ROOT / "evaluation/golden-set-v1.md").read_text(encoding="utf-8")
case_ids = re.findall(r"^## (GS-\d{2})", case_text, flags=re.MULTILINE)
if len(case_ids) != 8 or len(set(case_ids)) != 8:
    print(f"FAIL: expected 8 unique Golden Set cases, found {case_ids}")
    sys.exit(1)

allowed = set(schema.get("properties", {}))
unknown = set(profile) - allowed
if unknown:
    print("FAIL: project profile contains unknown fields:", ", ".join(sorted(unknown)))
    sys.exit(1)

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
for phrase in ("Default project mode", "Maintainer mode", "Do not ask an ordinary user"):
    if phrase not in skill:
        print(f"FAIL: SKILL.md missing expected guidance: {phrase}")
        sys.exit(1)

print("PASS: required files, JSON templates, 8 Golden Set cases and low-burden operating guidance.")
