"""Cite the composed master without rewriting the original Luther export."""
import hashlib
import json
import re
from pathlib import Path


def sha(data):
    return hashlib.sha256(data).hexdigest()


def cite(text, supplement, files, site):
    def read(name):
        return json.loads((site / name).read_bytes())

    registry = read('agent/hashkeys.json')
    catalog = {**registry['pages'], **registry['charter']['pages'],
               'research.html': registry['research']}
    records = {}

    def add(key, revision, **fields):
        if key in records or not re.fullmatch(r'(luther|rhapaper):[a-f0-9]{20}', key):
            raise ValueError('Duplicate or invalid identity ' + key)
        if not re.fullmatch('[a-f0-9]{64}', revision):
            raise ValueError('Invalid revision ' + key)
        pin = key + '@' + revision
        records[key] = dict(pin=pin, revision=revision, **fields)
        return f'<a id="{pin}" href="#{pin}"><code>{pin}</code></a>'

    def new_identity(kind, slug, revision, **fields):
        mint = 'ecta:v1|luther|' + kind + '|' + slug
        key = 'luther:' + sha(mint.encode())[:20]
        link = add(key, revision, mint=mint, **fields)
        return f'<small id="{key}">{link}</small>'

    def original(match):
        page = match[1] + '.html'
        if page == 'rail-charter.html':
            link = new_identity('section', 'rail-charter', sha((site/page).read_bytes()),
                                source=page, basis='exported Charter reading sequence before wiki styling')
        else:
            row = catalog[page]
            if match[2] != row['key']:
                raise ValueError('Changed source key for ' + page)
            basis = 'revision' if row.get('revision') else 'body_sha256'
            link = add(row['key'], row[basis], source=page, basis='agent/hashkeys.json ' + basis)
        return match[0] + '<div class="meta">Cite · ' + link + '</div>'

    text, count = re.subn(r'<section id="([^"]+)"><div id="([^"]+)">.*?</div>', original, text)
    if count != 230:
        raise ValueError(f'Check the original reading order ({count} pages)')
    graph = read('agent/research/graph.json')
    for pin in graph['reading_order']:
        if not pin.startswith('rhapaper:'):
            continue
        key, rev = pin.split('@')
        old = f'<code>{pin}</code>'
        if text.count(old) != 1 or graph['nodes'][pin]['key'] != key:
            raise ValueError('Missing research pin ' + pin)
        text = text.replace(old, add(key, rev, source='research.html', basis='agent/research/graph.json'))

    # Hash source pages before the one-page link rewrites or host-specific asset changes.
    for slug in re.findall(r'<section id="(why-patrons|patron-rail|mudlark[^"]*)">', supplement):
        page = slug + '.html'
        link = new_identity('section', slug, sha(files[page].encode()), source=page,
                            basis='UTF-8 standalone Pages HTML before mirror substitutions')
        start = f'<section id="{slug}">'
        supplement = supplement.replace(start, start + '<div class="meta">Cite · ' + link + '</div>', 1)

    steps = json.loads(Path(__file__).with_name('mudlark').joinpath('steps.json').read_bytes())
    for step, operator, scope, ticket, request, reply in steps:
        phase = {'W':'workshop', 'G':'genesis'}[step[0]]
        fragment = f'mudlark-{phase}-step-{int(step[1:])}'
        target = f'<article id="{fragment}"'
        if supplement.count(target) != 1:
            raise ValueError('Missing trial step ' + step)
        packet = [step, operator, scope, ticket, request, reply]
        rev = sha(json.dumps(packet, ensure_ascii=False, separators=(',', ':')).encode())
        link = new_identity('receipt', 'mudlark-' + ticket, rev, source=fragment,
                            basis='compact UTF-8 JSON of packet in recorded order', packet=packet)
        end = supplement.index('</h2>', supplement.index(target)) + len('</h2>')
        supplement = supplement[:end] + '<div class="meta">Cite · ' + link + '</div>' + supplement[end:]

    guide = f'''<div class="box" id="how-to-cite"><b>How to cite this edition</b>
<p>Use the linked <code>key@revision</code> beside the passage you read. The key names the subject.
The revision identifies the source version. Copy the link to return to that version on this page.
For a trial claim, cite the step and its ticket. Research proposals describe questions awaiting investigation.</p>
<p><a href="master-hashkeys.json">One-page citation register</a> ·
<a href="agent/hashkeys.json">Original source keys</a> ·
<a href="#end-of-wiki">End marker</a></p></div>'''
    result = text.replace('<nav aria-label="Sections">', guide + '<nav aria-label="Sections">', 1) + supplement
    anchors = set(re.findall(r' id="([^"]+)"', result))
    for key, entry in records.items():
        if key not in anchors or entry['pin'] not in anchors:
            raise ValueError('Unresolved citation ' + key)
    return result, json.dumps(dict(document='master.html', count=len(records), entries=records),
                              ensure_ascii=False, indent=2) + '\n'
