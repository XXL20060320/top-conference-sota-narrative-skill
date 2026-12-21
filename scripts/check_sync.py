#!/usr/bin/env python3
"""Verify the English (canonical) and Chinese skill versions stay in sync.

Checks, per file pair:
- identical relative file structure in both skill folders
- SKILL.md frontmatter present with name and description
- every references/*.md linked from its SKILL.md
- no CJK characters in the English version
- equal counts of level-2 headings (structure drift detector)

Exit code 0 = in sync, 1 = drift found. Run from the repo root:
    python3 scripts/check_sync.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EN = ROOT / "skills" / "top-conference-sota-narrative-en"
ZH = ROOT / "skills" / "top-conference-sota-narrative"

problems = []


def rel_files(base):
    return sorted(
        str(p.relative_to(base)) for p in base.rglob("*") if p.is_file()
    )


en_files, zh_files = rel_files(EN), rel_files(ZH)
if en_files != zh_files:
    problems.append(
        f"file structure differs:\n  EN only: {sorted(set(en_files) - set(zh_files))}"
        f"\n  ZH only: {sorted(set(zh_files) - set(en_files))}"
    )

for base, label in [(EN, "EN"), (ZH, "ZH")]:
    skill = (base / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not m or "name:" not in m.group(1) or "description:" not in m.group(1):
        problems.append(f"{label} SKILL.md frontmatter missing name/description")
    for ref in sorted((base / "references").glob("*.md")):
        if ref.name not in skill:
            problems.append(f"{label} references/{ref.name} not linked from SKILL.md")

for rel in en_files:
    if rel.endswith(".md"):
        text = (EN / rel).read_text(encoding="utf-8")
        cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
        if cjk:
            problems.append(f"EN {rel} contains {cjk} CJK characters")

for rel in set(en_files) & set(zh_files):
    if rel.endswith(".md"):
        en_h = len(re.findall(r"^## ", (EN / rel).read_text(encoding="utf-8"), re.M))
        zh_h = len(re.findall(r"^## ", (ZH / rel).read_text(encoding="utf-8"), re.M))
        if en_h != zh_h:
            problems.append(
                f"heading count drift in {rel}: EN has {en_h} level-2 headings, ZH has {zh_h}"
            )

if problems:
    print("OUT OF SYNC:")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print(f"In sync: {len(en_files)} files per version, structure and headings match.")
