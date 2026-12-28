"""Produce a static copy of Luther, resolving the Pages permalinks locally."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "_site"
sources = [ROOT / "luther.html", ROOT / "luther-llms.txt"]
for folder in ("articles", "guides", "reference", "reading-sequences", "assets", "agent", "evidence"):
    sources.extend(p for p in (ROOT / folder).rglob("*") if p.is_file())
seen = set()
for source in sources:
    content = source.read_bytes()
    route = {"luther.html": Path("index.html"), "luther-llms.txt": Path("llms.txt")}.get(source.name, source.relative_to(ROOT))
    if route.parts[0] in {"articles", "guides", "reference", "reading-sequences", "assets"}:
        front = re.match(rb"---\r?\npermalink: /([A-Za-z0-9._-]+)\r?\nlayout: null\r?\n---\r?\n", content)
        if not front or front[1].decode() != source.name:
            raise ValueError(f"Check permalink in {source}")
        route = Path(source.name)
        content = content[front.end():]
    if route in seen:
        raise ValueError(f"Duplicate route {route}")
    seen.add(route)
    target = DEST / route
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(content)
for route in seen:
    if route.suffix in {".json", ".txt", ".html", ".js"} and re.search(
        rb"rhapaper:|agent/research[./]|research/nodes/|researchPapers|123 proposed papers", (DEST / route).read_bytes()
    ):
        raise ValueError(f"Retired research collection in {route}")
print(f"Exported {len(seen)} files to {DEST}")

from master import build

edition = build(DEST, seen)
from compendium import render
render(DEST, seen, edition.decode("utf8"))
