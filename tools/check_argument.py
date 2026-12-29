"""Fail when the argument or a definition refers to something missing."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import argument as a

ROOT = Path(__file__).resolve().parent.parent


def check(root=ROOT):
    root = Path(root)
    text = (root / 'tools/edition/argument.txt').read_text('utf8')
    lines = a.parse(text)
    errors = a.lint_argument(lines)
    support = json.loads((root / 'tools/edition/support.json').read_text('utf8'))
    core = json.loads((root / 'tools/edition/core.json').read_text('utf8'))
    ids = [r['topic']['id'] for r in core]
    glossary = {x['topic']: x for x in json.loads((root / 'agent/glossary.json').read_text('utf8'))}
    texts = {i: glossary[i]['definition'] + ' ' + glossary[i].get('explanation', '') for i in ids if i in glossary}
    errors += a.lint_support(support['definitions'], set(ids), texts, support['aliases'])
    keys = {r['topic']['key']: r['topic']['key'] + '@' + r['topic']['revision'] for r in core}
    reg = json.loads((root / 'agent/hashkeys.json').read_text('utf8'))
    pages = {**reg['pages'], **reg['charter']['pages']}
    by_key = {v['key']: v.get('path', k) for k, v in pages.items()}
    relations, rel_errors = a.charter_relations(root / 'agent/charter', keys, by_key, root)
    errors += rel_errors
    return lines, relations, errors


if __name__ == '__main__':
    lines, relations, errors = check()
    for e in errors:
        print(e)
    if errors:
        sys.exit(1)
    conclusions = sum(1 for l in lines if l['kind'] in ('so', 'so?'))
    open_count = sum(1 for l in lines if l['kind'] in ('test', 'so?'))
    print(f'argument ok: {len(lines)} lines, {conclusions} conclusions, {open_count} open; {len(relations)} charter relations resolve')
