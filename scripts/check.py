"""Fails the run before anything broken is committed: every picture the README names exists, and every SVG parses."""
import pathlib, re, sys, xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
readme = (ROOT / "README.md").read_text(encoding="utf-8")
named = sorted(set(re.findall(r'(?:src|srcset|href)="\./([^"#]+)"', readme) + re.findall(r'\]\(\./([^)#]+)\)', readme)))
problems = [f"README names a file that is not there: {p}" for p in named if not (ROOT / p).exists()]
for svg in sorted((ROOT / "assets").glob("*.svg")):
    try:
        ET.parse(svg)
    except ET.ParseError as exc:
        problems.append(f"{svg.name} is not valid XML: {exc}")
for p in problems:
    print(f"::error::{p}")
print(f"checked {len(named)} linked files, {len(problems)} problems")
sys.exit(1 if problems else 0)
