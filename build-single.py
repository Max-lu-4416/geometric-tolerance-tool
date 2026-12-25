#!/usr/bin/env python3
"""Bundle Web/index.html + Web/data.js into one self-contained HTML file."""
from pathlib import Path

here = Path(__file__).resolve().parent
html = (here / "index.html").read_text(encoding="utf-8")
data = (here / "data.js").read_text(encoding="utf-8")
single = html.replace('<script src="data.js"></script>', "<script>\n" + data + "</script>")
assert single != html, "data.js script tag not found"
out = here / "dist" / "几何公差查询工具-Web版.html"
out.parent.mkdir(exist_ok=True)
out.write_text(single, encoding="utf-8")
print(out, len(single.encode("utf-8")), "bytes")
