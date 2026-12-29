"""Parse, lint and render the RHA argument and the definition support map."""
import html
import json
import re
from pathlib import Path

LINE = re.compile(r'^([^\s|]+) \| (def|given|test|so\?|so) \| (.+?) \|(.*)$')
NAME = re.compile(r'^[a-z0-9-]+$')
KEY = re.compile(r'luther:[a-f0-9]{20}')


def parse(text):
    lines = []
    for number, raw in enumerate(text.split('\n'), 1):
        m = LINE.match(raw.rstrip())
        if m:
            frm = [x.strip() for x in m[4].split(',') if x.strip()]
            lines.append(dict(name=m[1], kind=m[2], prop=m[3].strip(), frm=frm, line=number))
    return lines


def _depends_open(by, name, seen=None):
    seen = seen if seen is not None else set()
    if name in seen or name not in by:
        return False
    seen.add(name)
    line = by[name]
    if line['kind'] in ('test', 'so?'):
        return True
    return any(_depends_open(by, x, seen) for x in line['frm'])


def _depends_test(by, name, seen=None):
    seen = seen if seen is not None else set()
    if name in seen or name not in by:
        return False
    seen.add(name)
    line = by[name]
    return line['kind'] == 'test' or any(_depends_test(by, x, seen) for x in line['frm'])


def lint_argument(lines, label='argument.txt'):
    errors = []
    err = lambda line, rule, msg: errors.append(f"{label}:{line['line']}: {rule} {line['name']}: {msg}")
    by, seen_names = {}, set()
    for line in lines:
        if not NAME.match(line['name']):
            err(line, 'A10', 'name must be lower-case letters, digits and hyphens')
        if line['name'] in seen_names:
            err(line, 'A1', 'duplicate name')
        seen_names.add(line['name'])
        by.setdefault(line['name'], line)
    position = {line['name']: i for i, line in enumerate(lines)}
    used = set()
    for i, line in enumerate(lines):
        used.update(line['frm'])
        if line['kind'] in ('def', 'given', 'test') and line['frm']:
            err(line, 'A3', 'a ' + line['kind'] + ' line takes no from')
        if line['kind'] in ('so', 'so?') and not line['frm']:
            err(line, 'A4', 'a conclusion must name its support')
        for dep in line['frm']:
            if dep not in by:
                err(line, 'A2', f'from names {dep}, which does not exist')
            elif position[dep] > i:
                err(line, 'A5', f'from names {dep}, which comes later')
    state = {}

    def visit(name, path):
        if state.get(name) == 2:
            return
        if state.get(name) == 1:
            err(by[name], 'A6', 'cycle: ' + ' > '.join(path + [name]))
            return
        state[name] = 1
        for dep in by[name]['frm']:
            if dep in by:
                visit(dep, path + [name])
        state[name] = 2
    for name in by:
        visit(name, [])
    for line in lines:
        if line['kind'] == 'so' and any(_depends_open(by, d) for d in line['frm']):
            err(line, 'A7', 'a plain conclusion rests on a test or on an open conclusion')
        if line['kind'] == 'so?' and not any(_depends_test(by, d) for d in line['frm']):
            err(line, 'A8', 'marked open but rests on no test')
        if line['kind'] in ('def', 'given', 'test') and line['name'] not in used:
            err(line, 'A9', 'noise: no conclusion names this line')
    return errors


def lint_support(support, definitions, texts, aliases, label='support.json'):
    """definitions: ids of core definitions. texts: id -> definition plus explanation."""
    errors = []
    for ident in definitions:
        if ident not in support:
            errors.append(f'{label}: D2 {ident}: no entry')
    for ident, entry in support.items():
        if ident not in definitions:
            errors.append(f'{label}: D1 {ident}: not a definition')
            continue
        for need in entry.get('needs', []):
            if need not in definitions:
                errors.append(f'{label}: D1 {ident}: needs {need}, which is not a definition')
        for other, names in aliases.items():
            if other == ident or other not in definitions:
                continue
            text = texts.get(ident, '')
            if any(re.search(r'\b' + re.escape(n) + r'\b', text, re.I) for n in names) \
                    and other not in entry.get('needs', []):
                errors.append(f'{label}: D3 {ident}: mentions {other}, not in needs')
    return errors


def charter_relations(charter_dir, core_keys, pages_by_key, root):
    """Return (relations, errors). Each relation: (file, line, name, key, target)."""
    relations, errors = [], []
    for path in sorted(Path(charter_dir).glob('*.md')):
        for number, raw in enumerate(path.read_text('utf8').split('\n'), 1):
            m = re.match(r'^- (.*?) `\[(' + KEY.pattern + r')\]`', raw)
            if not m:
                continue
            key = m[2]
            if key in core_keys:
                target = '#' + core_keys[key]
            elif key in pages_by_key and (Path(root) / pages_by_key[key]).exists():
                target = pages_by_key[key]
            else:
                errors.append(f'{path.name}:{number}: D5 {m[1]}: key {key} resolves to no definition or page')
                continue
            relations.append((path.name, number, m[1], key, target))
    return relations, errors


def render_json(lines):
    used_by = {}
    for line in lines:
        for dep in line['frm']:
            used_by.setdefault(dep, []).append(line['name'])
    return dict(schema='rha/argument/1', lines=[
        dict(name=l['name'], kind=l['kind'], proposition=l['prop'], from_=l['frm'],
             used_by=used_by.get(l['name'], []), open=l['kind'] in ('test', 'so?') or False)
        for l in lines])


def render_html(text):
    out, lines = ['<section id="argument"><h2>The argument</h2>'], parse(text)
    open_names = {l['name'] for l in lines if l['kind'] in ('test', 'so?')}
    used_by = {}
    for line in lines:
        for dep in line['frm']:
            used_by.setdefault(dep, []).append(line['name'])
    link = lambda n: f'<a href="#arg-{n}">{html.escape(n)}</a>'
    in_list = False
    for raw in text.split('\n'):
        m = LINE.match(raw.rstrip())
        if m:
            if in_list:
                out.append('</ul>'); in_list = False
            name, kind, prop = m[1], m[2], m[3].strip()
            frm = [x.strip() for x in m[4].split(',') if x.strip()]
            note = ''
            if kind == 'test':
                note = ' <b>untested</b>'
            elif kind == 'so?':
                note = ' <b>rests on an untested premise</b>'
            cls = ' class="open"' if name in open_names else ''
            out.append(f'<p id="arg-{name}"{cls}><code>{html.escape(name)}</code> <i>{html.escape(kind)}</i>{note} '
                       f'{html.escape(prop)}'
                       + (' <small>from: ' + ', '.join(link(x) for x in frm) + '</small>' if frm else '')
                       + (' <small>used by: ' + ', '.join(link(x) for x in used_by[name]) + '</small>' if name in used_by else '')
                       + '</p>')
        elif raw.startswith('## '):
            if in_list:
                out.append('</ul>'); in_list = False
            out.append('<h3>' + html.escape(raw[3:]) + '</h3>')
        elif raw.startswith('# '):
            continue
        elif raw.startswith('- '):
            if not in_list:
                out.append('<ul>'); in_list = True
            out.append('<li>' + html.escape(raw[2:]) + '</li>')
        elif raw.strip():
            if in_list:
                out.append('</ul>'); in_list = False
            out.append('<p>' + html.escape(raw) + '</p>')
    if in_list:
        out.append('</ul>')
    out.append('</section>')
    return ''.join(out)
