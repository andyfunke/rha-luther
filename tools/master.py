"""Compose the public reading edition from current routed pages, without a browser."""
from collections import Counter

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def build(site, routes):
    def read(route):
        return (site / route).read_text(encoding="utf-8")

    rails = json.loads(read("agent/index.json"))["rails"]
    charter = next(r for r in rails if r["id"] == "charter")
    groups = [("Technological Charter", [f"article-{s}.html" for s in charter["steps"]])]
    contents = re.split(r'<h2 id="section-\d+">(.*?)</h2>', read("index.html"))
    for name, block in zip(contents[1::2], contents[2::2]):
        groups.append((name, re.findall(r'href="(article-[^"]+\.html)"', block)))
    core = sum(len(a) for _, a in groups[1:])
    groups += [
        ("Research", ["research.html"]),
        ("Guides and reference", ["mechanical.html", "operations.html", "specimens.html",
         "examination.html", "cases.html", "glossary.html", "alphabetical.html",
         "sources.html", "agent.html"]),
        ("Reading sequences", ["rails.html"] + [f"rail-{r['id']}.html" for r in rails]),
    ]
    pages = [p for _, items in groups for p in items]
    expected = {str(p) for p in routes if p.parent == Path(".") and p.suffix == ".html"} - {"index.html"}
    if Counter(pages) != Counter(sorted(expected)):
        raise ValueError(f"Check master order: {expected ^ set(pages)}, duplicates: "
                         f"{[p for p,n in Counter(pages).items() if n > 1]}")
    graph = json.loads(read("agent/research/graph.json"))
    pins = [p for p in graph["reading_order"] if p.startswith("rhapaper:")]
    catalog = json.loads(read("agent/hashkeys.json"))["pages"]
    toc, sections = [], []
    for n, (name, items) in enumerate(groups, 1):
        toc.append(f'<a href="#part-{n}">{name}</a>')
        sections.append(f'<h2 id="part-{n}">{n:02} &nbsp; {name}</h2>')
        for page in items:
            src = read(page)
            slug = page[:-5]
            keys = re.findall(r'name="luther-hashkey" content="([^"]+)"', src)
            key = keys[0] if keys else "page-"+slug
            if page in catalog and catalog[page]["key"] != key:
                raise ValueError(f"Hashkey mismatch in {page}")
            if page.startswith("article-"):
                topic = json.loads(read("agent/topics/" + slug[8:] + ".json"))["topic"]
                if topic["key"] != key:
                    raise ValueError(f"Topic mismatch in {page}")
            pin = ""
            if page.startswith("article-"):
                pin = f'<p><small>{key}@{topic["revision"]}</small></p>'
            if page == "research.html":
                body = src.split('<body id="top">')[1].split("<script")[0].replace('style="color:white"', '')
                body = re.sub(r'<input[^>]*>|<button.*?</button>|<label.*?</label>', '', body, flags=re.S)
                found = re.findall(r'<small id="(rhapaper:[^"]+)"', body)
                if found != [graph["nodes"][pin]["key"] for pin in pins]:
                    raise ValueError("Research order differs from graph")
                it = iter(pins)
                body = re.sub(r'</small></footer></article>', lambda m:
                    f'<br><code>{next(it)}</code>' + m[0], body)
            else:
                body = re.search(r'<main[^>]*>(.*?)</main>', src, re.S)[1]
            body = re.sub(r'<div id="calculation".*?</div>',
                          f'<p><a href="{page}#calculation">Open interactive calculation</a></p>', body, flags=re.S)
            body = re.sub(r'(<\/?h)([1-5])(?=[ >])', lambda m: m[1]+str(min(6,int(m[2])+2)), body)
            body = body.replace(f' id="{key}"', '')
            def anchor(a):
                if a == "top" and slug == "research":
                    return key
                return a if a.startswith(("luther:", "rhapaper:")) else slug+"--"+a
            body = re.sub(r' id="([^"]+)"', lambda m: f' id="{anchor(m[1])}"', body)
            body = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{anchor(m[1])}"', body)
            body = re.sub(r'href="([^"#]+)\.html"', lambda m:
                          f'href="#{m[1]}"' if m[1]+".html" in expected else m[0], body)
            body = body.replace('href="research.html#', 'href="#research--')
            body = re.sub(r'href="index.html#section-(\d+)"',
                          lambda m: f'href="#part-{int(m[1])+1}"', body)
            sections.append(f'<section id="{slug}"><div id="{key}"><a href="{page}">Original page</a>'
                            f' · <a href="#contents">Contents</a> · <a href="#{key}">{key}</a></div>{body}{pin}</section>')
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Luther | Complete RHA compendium</title>
<style>
body{{max-width:76ch;margin:auto;padding:4vw 5vw 12vh;background:#faf8f1;color:#202c30;font:1.14rem/1.65 Georgia,serif;overflow-wrap:anywhere}}
a{{color:#075b60;text-underline-offset:.17em}}a:focus-visible{{outline:3px solid #ab4a28}}
h1,h2,h3,h4{{line-height:1.16;text-wrap:balance}}h1{{font-size:clamp(2.3rem,7vw,4rem);margin:.45em 0}}
h2{{color:#873a1e;margin-top:3em;border-bottom:2px solid;padding-bottom:.5em}}
h3{{font-size:1.8rem}}nav,section>div:first-child,small,footer{{font: .94rem/1.6 system-ui}}
nav a{{display:inline-block;margin:.3em 1em .3em 0}}section{{border-top:1px solid #bdbfb6;padding-top:1em;margin:2em 0}}
table{{display:block;overflow:auto;border-collapse:collapse}}th,td{{padding:.5em;border:1px solid #bbb;vertical-align:top}}
pre{{white-space:pre-wrap}}:target{{scroll-margin-top:1em}}:target>h3,div:target{{background:#ffedbd}}
</style></head><body><header id="contents"><a href="index.html">Luther home</a>
<h1>The RHA compendium</h1><p>Read the {len(charter["steps"])} Charter chapters, {core} articles and {len(pins)} research proposals in order.
Use Find to jump to a subject or hashkey. Each original page links to its interactive tools.</p>
<nav aria-label="Sections">{' '.join(toc)}</nav></header><main>
""" + "\n".join(sections) + "\n</main></body></html>\n"
    ids = re.findall(r' id="([^"]+)"', doc)
    missing = set(re.findall(r'href="#([^"]+)"', doc)) - set(ids)
    duplicates = [i for i,n in Counter(ids).items() if n > 1]
    if missing or duplicates or "<script" in doc or any(pin not in doc for pin in pins):
        raise ValueError(f"Check master links and research pins: {missing}, {duplicates}")
    return doc.encode("utf-8")
