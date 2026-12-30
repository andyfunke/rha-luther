"""Home glossary index, keyed master mirror, long articles and Patron name notes.

Hash keys and revisions are minted by Supergit (tools/mint_wiki_keys.py) and stored in
tools/edition/wiki-keys.json. This module only reads them and refuses stale ones.
"""
import hashlib, json
from html import escape

def esc(s):
    return escape(s, quote=True)

def block_bytes(kind, name, parts):
    """The exact bytes a key and revision cover for one block."""
    return ('\n'.join(parts) + '\n').encode('utf8')

class Wiki:
    def __init__(self, src):
        self.src = src
        w = json.loads((src/'wiki.json').read_text('utf8'))
        self.groups, self.overrides = w['groups'], w['items']
        self.names = json.loads((src/'docs/names.json').read_text('utf8'))
        self.docs = {n: (src/'docs'/(n+'.html')).read_text('utf8')
                     for n in ('flow-and-trough', 'three-flow-states', 'ada-lovelace', 'ariadne')}
        self.keys = json.loads((src/'wiki-keys.json').read_text('utf8')) if (src/'wiki-keys.json').exists() else {}

    def resolve(self, lookup, exists):
        """Return groups of item dicts. lookup(id) gives (title, text, href) or None."""
        out = []
        for g in self.groups:
            items = []
            for i in g['ids']:
                o = self.overrides.get(i, {})
                need = not (o.get('title') and o.get('text') and o.get('href'))
                base = (lookup(o.get('from', i)) if need else None) or (None, None, None)
                title = o.get('title') or base[0]
                text = o.get('text') or base[1]
                href = o.get('href') or base[2]
                assert title and text and href, i
                assert exists(href), (i, href)
                items.append(dict(id=i, title=title, text=text, href=href))
            out.append(dict(title=g['title'], blurb=g['blurb'], items=items))
        return out

    def item_parts(self, it):
        return [it['title'], it['text'], it['href']]

    def blocks(self, groups):
        b = {}
        for g in groups:
            for it in g['items']:
                b['item-'+it['id']] = block_bytes('item', it['id'], self.item_parts(it))
        for n, body in self.docs.items():
            b['doc-'+n] = body.encode('utf8')
        for n, body in self.names.items():
            b['name-'+n] = block_bytes('name', n, [body])
        return b

    def check_keys(self, groups):
        for slug, data in self.blocks(groups).items():
            k = self.keys.get(slug)
            assert k, 'unminted wiki block: '+slug+' (run tools/mint_wiki_keys.py)'
            assert k['revision'] == hashlib.sha256(data).hexdigest() and k['bytes'] == len(data), \
                'stale wiki block: '+slug+' (run tools/mint_wiki_keys.py)'
        return len(self.keys)

    def demarcate(self, slug, body_html, anchor=None):
        k = self.keys[slug]
        head = f'&lt;&lt;&lt; BEGIN {k["key"]} | {k["bytes"]} bytes | sha256 {k["revision"]} &gt;&gt;&gt;'
        tail = f'&lt;&lt;&lt; END {k["key"]} &gt;&gt;&gt;'
        a = f' id="{anchor}"' if anchor else ''
        return f'<div class="demarc"{a}><p class="mark">{head}</p>{body_html}<p class="mark">{tail}</p></div>'

    def name_note(self, tid):
        if tid not in self.names:
            return ''
        return self.demarcate('name-'+tid, f'<h3 id="name-{tid}">Why this name</h3><p>{self.names[tid]}</p>')

    def home_html(self, groups):
        n = sum(len(g['items']) for g in groups)
        out = [f'<section id="wiki-index"><h2>Glossary index</h2>'
               f'<p>{n} terms in {len(groups)} groups. Every term links to its page and appears on the <a href="master.html#wiki-index">master page</a> with a hashkey.</p>'
               '<p><label>Filter the index <input id="wiki-filter" type="search" autocomplete="off" placeholder="Type a term"></label> <span id="wiki-count"></span></p>']
        for gi, g in enumerate(groups, 1):
            out.append(f'<section class="wiki-group" id="wiki-group-{gi}"><h3>{esc(g["title"])}</h3><p class="meta">{esc(g["blurb"])}</p><ul class="toc">')
            for it in g['items']:
                out.append(f'<li id="wiki-{it["id"]}"><a href="{esc(it["href"])}"><strong>{esc(it["title"])}</strong></a> · {esc(it["text"])}</li>')
            out.append('</ul></section>')
        out.append('</section>')
        out.append('<script>(function(){const f=document.getElementById("wiki-filter"),c=document.getElementById("wiki-count");'
                   'if(!f)return;const li=[...document.querySelectorAll("#wiki-index li")];'
                   'function run(){const q=f.value.trim().toLowerCase();let n=0;li.forEach(x=>{const m=!q||x.textContent.toLowerCase().includes(q);x.hidden=!m;if(m)n++});'
                   'document.querySelectorAll("#wiki-index .wiki-group").forEach(s=>{s.hidden=![...s.querySelectorAll("li")].some(x=>!x.hidden)});'
                   'c.textContent=q?n+" match"+(n==1?"":"es"):""}f.addEventListener("input",run)})()</script>')
        return ''.join(out)

    def master_index_html(self, groups):
        n = sum(len(g['items']) for g in groups)
        out = [f'<section id="wiki-index"><h2>Glossary index</h2><p>{n} terms. Each block is demarcated by its Supergit hashkey, its byte length and the sha256 of its bytes.</p>']
        for g in groups:
            out.append(f'<h3>{esc(g["title"])}</h3>')
            for it in g['items']:
                body = f'<p><a href="{esc(it["href"])}"><strong>{esc(it["title"])}</strong></a> · {esc(it["text"])}</p>'
                out.append(self.demarcate('item-'+it['id'], body, 'wk-'+it['id']))
        out.append('</section>')
        return ''.join(out)

    def master_docs_html(self):
        titles = {'flow-and-trough': 'Flow and Trough', 'three-flow-states': 'Three Flow States', 'ada-lovelace': 'Ada Lovelace the Patron'}
        out = []
        for n, t in titles.items():
            body = f'<h2>{esc(t)}</h2>' + self.docs[n].replace('<h2>', '<h3>').replace('</h2>', '</h3>')
            out.append(self.demarcate('doc-'+n, body, 'article-'+n))
        return '<section id="wiki-articles">'+''.join(out)+'</section>'

    def article_page(self, n, title):
        return f'<h1>{esc(title)}</h1>' + self.docs[n] + '<p><a href="master.html#article-'+n+'">Read in the master page</a> · <a href="index.html#wiki-index">Glossary index</a></p>'

    def ariadne_extra(self):
        return self.demarcate('doc-ariadne', self.docs['ariadne'])

    def agent_json(self, groups):
        return dict(schema='luther/wiki-index/1',
                    description='Glossary index. Each block has a Supergit key and the sha256 of the exact bytes it covers.',
                    groups=[dict(title=g['title'], items=[dict(id=i['id'], term=i['title'], text=i['text'], url=i['href'],
                              key=self.keys['item-'+i['id']]['key'], revision=self.keys['item-'+i['id']]['revision']) for i in g['items']]) for g in groups],
                    articles={n: dict(key=self.keys['doc-'+n]['key'], revision=self.keys['doc-'+n]['revision']) for n in self.docs},
                    patron_names={n: dict(key=self.keys['name-'+n]['key'], revision=self.keys['name-'+n]['revision']) for n in self.names})

def mint(hashing, blocks):
    """Ask Supergit for every key and revision. Nothing is hashed by hand here."""
    import subprocess, sys
    def run(*args, stdin=None):
        r = subprocess.run([sys.executable, '-B', str(hashing), *args], input=stdin, capture_output=True, check=True)
        return json.loads(r.stdout)
    out = {}
    for slug, data in sorted(blocks.items()):
        key = run('key', 'luther', 'wiki', slug)['key']
        rec = run('receipt', '-', stdin=data)
        assert rec['byte_length'] == len(data)
        out[slug] = dict(key=key, revision=rec['receipt_sha256'], bytes=len(data))
    return out
