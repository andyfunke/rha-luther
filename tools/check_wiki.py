"""Checks for the glossary index, its master mirror, the name notes and the reference-link rule."""
import json, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ID = re.compile(r'\bid="([^"]+)"')
REF = re.compile(r'https://(?:github\.com/andyfunke/(?!rha-wiki/|luther-skill/)[A-Za-z0-9_.-]+/(?:blob|tree|commit|raw)/|raw\.githubusercontent\.com/andyfunke/(?!rha-wiki/|luther-skill/))')
SKIP = ('tools/edition/RHA-Research', 'tools/edition/RHA-Universe', 'tools/edition/RHA-Sources', '_site/')

def check():
    errors = []
    w = json.loads((ROOT/'agent/wiki.json').read_text('utf8'))
    items = [i for g in w['groups'] for i in g['items']]
    if not 60 <= len(items) <= 80:
        errors.append(f'glossary index has {len(items)} items, expected 60 to 80')
    home = (ROOT/'index.html').read_text('utf8')
    master = (ROOT/'master.html').read_text('utf8')
    ids = {}
    for i in items:
        if f'id="wiki-{i["id"]}"' not in home:
            errors.append('home page lacks item '+i['id'])
        if f'BEGIN {i["key"]} | ' not in master or f'END {i["key"]} &gt;' not in master:
            errors.append('master page lacks keyed block for '+i['id'])
        if f'sha256 {i["revision"]}' not in master:
            errors.append('master revision differs for '+i['id'])
        name, _, frag = i['url'].partition('#')
        f = ROOT/name
        if not f.is_file():
            errors.append(f'{i["id"]}: {name} does not exist'); continue
        if frag and frag not in ids.setdefault(name, set(ID.findall(f.read_text('utf8')))):
            errors.append(f'{i["id"]}: anchor #{frag} missing in {name}')
    for need in ('five-invariants', 'decompose', 'enumerate', 'recursion', 'boundary', 'convergence', 'flow-trough', 'three-flow-states', 'superlativity', 'coherence', 'lovelace', 'ariadne'):
        if need not in {i['id'] for i in items}:
            errors.append('flagship term missing: '+need)
    for n, d in w['articles'].items():
        if f'BEGIN {d["key"]} | ' not in master:
            errors.append('master lacks article block '+n)
    names = json.loads((ROOT/'tools/edition/docs/names.json').read_text('utf8'))
    glossary = (ROOT/'glossary.html').read_text('utf8')
    for n in names:
        if f'id="name-{n}"' not in master or f'id="name-{n}"' not in glossary:
            errors.append('name note missing for '+n)
        if n in w['patron_names'] and f'BEGIN {w["patron_names"][n]["key"]} | ' not in master:
            errors.append('name note unkeyed on master for '+n)
    required = {'hecate', 'megistus', 'janus', 'archimedes', 'daedalus', 'ariadne', 'jacquard', 'ada', 'horus', 'legis', 'chiron'}
    for n in sorted(required - set(names)):
        errors.append('Patron without a name note: '+n)
    tracked = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    bad = 0
    for f in tracked:
        if not f or f.startswith(SKIP):
            continue
        try:
            t = (ROOT/f).read_text('utf8')
        except (UnicodeDecodeError, OSError):
            continue
        if REF.search(t):
            bad += 1
            errors.append('reference link in '+f)
    return len(items), len(w['groups']), errors

if __name__ == '__main__':
    n, g, errors = check()
    if errors:
        print('\n'.join(errors[:40])); sys.exit(1)
    print(f'wiki ok: {n} items in {g} groups, all keyed on master, no reference links')
