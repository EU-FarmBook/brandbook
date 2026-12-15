#!/usr/bin/env python3
"""Inline every local asset referenced from src/index.html as a data URI,
producing one self-contained file: eu-farmbook-brandbook.html"""
import base64, pathlib, re

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "eu-farmbook-brandbook.html"
MIME = {"svg": "image/svg+xml", "png": "image/png", "jpg": "image/jpeg", "woff2": "font/woff2"}
html = (SRC / "index.html").read_text(encoding="utf-8")
cache = {}

def data_uri(m):
    rel = m.group(0)
    if rel not in cache:
        p = SRC / rel
        cache[rel] = f"data:{MIME[p.suffix[1:]]};base64," + base64.b64encode(p.read_bytes()).decode()
    return cache[rel]

# icon names built in JS (assets/ph-<weight>/<name>.svg) are expanded to literal paths first
html = re.sub(r"(?:assets|img|fonts)/[\w./-]+?\.(?:svg|png|jpg|woff2)", data_uri, html)
OUT.write_text(html, encoding="utf-8")
print(f"{OUT.name}: {OUT.stat().st_size / 1024:.0f} KB, {len(cache)} assets inlined")
