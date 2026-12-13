#!/usr/bin/env python3
"""Build Endocrine_Histology.pptx with Pandoc; no python-pptx is used."""
from pathlib import Path
import re
import shutil
import subprocess
import zipfile
from lxml import etree

BASE = Path(__file__).resolve().parent
MD = BASE / "Endocrine_Histology.md"
REF = BASE / "reference_4x3.pptx"
OUT = BASE / "Endocrine_Histology.pptx"

for required in (MD, REF):
    if not required.exists():
        raise SystemExit(f"Missing required file: {required}")

# Check every Markdown image reference before building.
md_text = MD.read_text(encoding="utf-8")
image_paths = re.findall(r"!\\[[^\\]]*\\]\\(([^)]+)\\)", md_text)
missing = [p for p in image_paths if not (BASE / p).exists()]
if missing:
    raise SystemExit("Missing image assets:\\n" + "\\n".join(missing))

pandoc = shutil.which("pandoc")
if not pandoc:
    raise SystemExit("Pandoc was not found. Install Pandoc and retry.")

cmd = [
    pandoc, str(MD),
    "-f", "markdown+fenced_divs+bracketed_spans",
    "-t", "pptx",
    "--reference-doc=" + str(REF),
    "--resource-path=" + str(BASE),
    "--slide-level=1",
    "-o", str(OUT),
]
subprocess.run(cmd, check=True, cwd=BASE)

# Apply #800000 to bold body runs. Slide titles remain black.
NS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
}
tmp = BASE / "Endocrine_Histology_styled.pptx"
with zipfile.ZipFile(OUT, "r") as zin:
    files = {name: zin.read(name) for name in zin.namelist()}

for name, data in list(files.items()):
    if not re.fullmatch(r"ppt/slides/slide\\d+\\.xml", name):
        continue
    root = etree.fromstring(data)
    for shape in root.xpath(".//p:sp", namespaces=NS):
        ph = shape.find(".//p:ph", NS)
        if ph is not None and ph.get("type") in ("title", "ctrTitle"):
            continue
        for run in shape.xpath('.//a:rPr[@b="1"] | .//a:defRPr[@b="1"]', namespaces=NS):
            fill = run.find("a:solidFill", NS)
            if fill is None:
                fill = etree.SubElement(run, "{%s}solidFill" % NS["a"])
            for child in list(fill):
                fill.remove(child)
            color = etree.SubElement(fill, "{%s}srgbClr" % NS["a"])
            color.set("val", "800000")
    files[name] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for name, data in files.items():
        zout.writestr(name, data)
tmp.replace(OUT)
print(f"Created {OUT}")
