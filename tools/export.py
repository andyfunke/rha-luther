"""Export the approved definition edition. Only the explicit catalogue feeds readers."""
from pathlib import Path
import json, html, re, hashlib, sys
from html import escape as esc
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'tools/edition'
PAGES = 'https://andyfunke.github.io/rha-wiki/'
SITE = ROOT / '_site'
sys.path.insert(0, str(Path(__file__).parent))
import argument as arg
import wikidocs
import os
import check_argument
rows = json.loads((SRC/'core.json').read_bytes())
topics = {r['topic']['id']:r['topic'] for r in rows}
assert len(rows) == len(topics) == 29
def pin(t):
    return t['key']+'@'+t['revision']
assert len({pin(t) for t in topics.values()}) == len(rows)
files = {}
reading=json.loads((SRC/'reading.json').read_bytes())
companion=json.loads((SRC/'companion.json').read_bytes())
invariants=['decompose','enumerate','recursion','boundary','convergence']
principles=['superlativity','coherence','convergence']
assert list(companion)[:5]==invariants
tools=list(companion)[5:]
original_ids=set(topics)
additional=reading['entries']
def digest(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

# Shared invariants have one definition. The companion supplies the worked material.
examples={}
for key in invariants:
    title,examples[key]=companion[key]
    if key not in topics:
        record=json.loads((ROOT/'agent/topics'/(key+'.json')).read_bytes())
        topics[key]=record['topic']
        if key=='enumerate' and topics[key]['title']=='Enumerate':
            topics[key]['title']=title
        rows.append(record)
    assert topics[key]['title']==title and topics[key]['id']==key
for key,item in additional.items():
    assert key not in topics
    section='Working vocabulary'
    topic=dict(item,id=key,section=section,key='luther:'+digest(['reading',key])[:20],
               revision=digest(item),sources=['edition'],status='Reading edition')
    topics[key]=topic
    rows.append(dict(topic=topic,sources={'edition':dict(title='Luther · owner-selected terminology')}))
assert set(reading['notes'])==set(topics)
assert set(reading['modules'].values())==set(reading['references'])
assert set(reading['abilities'])==set(reading['modules'])|{'patron'}
assert len({pin(t) for t in topics.values()})==len(topics)
import copy
stored_rows = copy.deepcopy(rows)
# Displayed names only. Keys, revisions, pins and the stored records stay as they are.
for _id,_name in {'ada':'Lovelace','megistus':'Megistus'}.items():
    _t=topics[_id]
    _t['aliases']=list(dict.fromkeys(list(_t['aliases'])+[_t['title']]))
    _t['title']=_name

revision = '2da866eb1b0df76ece071674b0a73a9321d89b6f'
edition = f"""<div class="constellation-release">
<p><strong>Published edition · {revision[:7]}</strong> · <a href="patron-rail.html">Explore the Patron rail</a></p>
<p>Workshop starts with Daedalus asking whether the requested result is already attainable. Janus challenges alternatives, Hecate identifies missing cases and Megistus turns retained requirements into rules and examples. Janus checks the final draft against feature and ROOT coverage. The owner decides whether to proceed.</p>
<p>For a new local Python application, Genesis takes the approval, the exact draft’s SHA-256 and feature cards that cover every approved rule. It prepares the Legis plan and binds Horus to supervise construction, examination, recovery and delivery. Other runtimes need a compatible host binding.</p>
<p>Luna can supply a fresh read-only turn for each Workshop request. Lightboard can record activity in a separate journal. Both are optional.</p>
</div>"""
def data(name, obj):
    files[name] = json.dumps(obj, ensure_ascii=False, indent=2)+'\n'
def link(url, title):
    return f'<a href="{esc(url)}">{esc(title)}</a>'
def article(t):
    if t['id'] in additional:
        return 'glossary.html#article-'+t['id']
    return 'article-'+t['id']+'.html'
def entry(t):
    return link(article(t),t['title'])
wk = wikidocs.Wiki(SRC)
def _lookup(i):
    if i in topics:
        t = topics[i]
        return t['title'], t['definition'], article(t)
    f = ROOT/'agent/topics'/(i+'.json')
    if not f.exists():
        return None
    t = json.loads(f.read_bytes())['topic']
    return t['title'], t['definition'], 'article-'+i+'.html'
_generated = {'article-flow-and-trough.html', 'article-three-flow-states.html', 'article-ada-lovelace.html'}
def _exists(href):
    name = href.split('#')[0]
    return name in _generated or (ROOT/name).exists() or name in ('glossary.html',)
wiki_groups = wk.resolve(_lookup, _exists)
if os.environ.get('MINT_WIKI_KEYS'):
    wk.keys = wikidocs.mint(Path(os.environ['SUPERGIT_HASHING']), wk.blocks(wiki_groups))
    (SRC/'wiki-keys.json').write_text(json.dumps(wk.keys, indent=1, ensure_ascii=False)+'\n', 'utf8')
wk.check_keys(wiki_groups)
def source(v):
    title = link(v['url'],v['title']) if v.get('url') else esc(v['title'])
    return title + (' · <code>'+esc(v['sha256'])+'</code>' if v.get('sha256') else '')
def ability_list(key):
    pairs=reading['abilities'].get(key,[])
    if not pairs:
        return ''
    info='<h3>Spells and abilities</h3>' if key=='patron' else '<h3>Operations and usage</h3>'
    info+='<dl>'+''.join('<dt><strong>'+esc(title)+'</strong></dt><dd>'+esc(body)+'</dd>' for title,body in pairs)+'</dl>'
    if key in reading['modules']:
        module=reading['modules'][key]
        info+='<p class="meta">'+esc(module)+' · registered module</p>'
    return info

def definition(r):
    t = r['topic']
    key=t['id']
    extra = '<p>'+esc(reading['notes'][key])+'</p>'+examples.get(key,'')+ability_list(key)+r.get('article','')
    if key in invariants:
        extra='<span id="guide-'+key+'"></span>'+extra
    if key=='patron':
        extra+='<p>'+link('master.html#abilities','Explore the Patron reference')+'</p>'
    if t['id']=='constellation':
        extra += edition
    extra += wk.name_note(key)
    if key=='ariadne':
        extra += wk.ariadne_extra()
    if key=='ada':
        extra += '<p><a href="article-ada-lovelace.html">Ada Lovelace the Patron</a> gives the full account: governor and supervisor, the three horizons, and why she is quiet in flow.</p>'
    if t['id']=='ada':
        extra += '<p><a href="article-governer.html">Governer</a> binds Ada’s choice to the current caller and permitted actions. See <a href="article-control-theory.html">Control theory</a> for how the returned evidence affects the next decision.</p>'
    if t['id']=='parallax':
        extra += '<p>Compare <a href="article-exo.html">Exoconvergence</a> to see how winning a hand can still leave value on the table.</p>'
    if 'previous' in r:
        prev=r['previous']
        former=t['key']+'@'+prev['revision']
        extra += f'<details id="{former}"><summary>Earlier wording · superseded</summary><p>{esc(prev["definition"])}</p><p>This earlier wording concerned causal attribution. The current definition concerns the two objectives.</p></details>'
    refs = ''.join('<li>'+source(v)+'</li>' for v in r['sources'].values())
    return f"""<section id="{pin(t)}"><h2 id="article-{t['id']}">{entry(t)}</h2>
<p>{esc(t['definition'])}</p>{extra}<p class="meta">{esc(t['status'])} · {link('master.html#'+pin(t),pin(t))}</p>
<details><summary>Sources</summary><ul>{refs}</ul></details></section>"""
groups = {}
for t in topics.values():
    group = {'Research register':'Representation','RHA family':'RHA family'}.get(t['section'], t['section'])
    groups.setdefault(group,[]).append(t)
menu = ''.join(link('definitions.html#section-'+str(i),g) for i,g in enumerate(groups,1))
nav = '<a href="index.html">Main page</a><a href="glossary.html">Glossary</a><a href="master.html">Full text</a><a href="sources.html">Sources</a>'
sidebar = f'<h2>Contents</h2>{menu}<h2>Patrons</h2><a href="why-patrons.html">Why Patrons?</a><a href="patron-rail.html">Where the Patrons fire</a><h2>Tools</h2><a href="luther-chat.html">Luther</a><a href="https://github.com/andyfunke/constellation">Constellation</a><a href="agent/index.json">Machine-readable index</a>'
def page(title, body, script=True, section_nav=''):
    js = '<script defer src="lookup.js?v=reading1"></script>' if script else ''
    search = '<form id="lookup" role="search" action="glossary.html"><input name="q" type="search" aria-label="Search definitions" placeholder="Search the RHA wiki" autocomplete="off" id="keyword"><button>Search</button><div id="matches" aria-live="polite"></div></form>' if script else ''
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)} · RHA Wiki</title>
<link rel="stylesheet" href="universe.css">{js}<link rel="alternate" type="application/json" href="agent/index.json"></head>
<body id="start"><a href="#main" class="skip">Skip to article</a>
<header class="mast"><div class="bar"><a class="brand" href="index.html">RHA <b>Wiki</b></a><div class="searchbar">{search}<a href="master.html">Full text for bots</a></div><nav class="mobile">{nav}</nav></div></header>
<div class="layout"><aside><h2>Navigation</h2>{nav}{section_nav or sidebar}</aside>
<main id="main"><div class="copy">{body}</div><footer class="site">{nav}<a href="#start">Back to top</a></footer></main></div></body></html>
"""
files['universe.css']=(SRC/'site.css').read_text('utf8')+"""
.meta,details li,code{overflow-wrap:anywhere}.meta,details{font-size:14px;color:#54595d}
.copy .entire{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 18px;padding:9px 0;border-bottom:1px solid #c8ccd1}
.entire strong{font:24px Georgia,serif}.entire span{font:14px Arial;color:#54595d}
.copy blockquote{margin:1em 0;border-left:3px solid #a2a9b1;padding:.4em 1em}
.copy .toc{columns:2 220px}.toc li{break-inside:avoid}section{scroll-margin-top:20px}
"""
lookup_script="""const q=document.querySelector('#keyword'),out=document.querySelector('#matches')
function update(){
 const normalize=value=>value.toLowerCase().trim().replace(/\\s*([\\^<>])\\s*/g,'$1')
 const term=normalize(q.value)
 out.replaceChildren()
 if(!term)return
 const hits=subjects.filter(t=>[t.title,...t.aliases,t.definition].some(v=>normalize(v).includes(term)))
 hits.sort((a,b)=>Number(b.title.toLowerCase().startsWith(term))-Number(a.title.toLowerCase().startsWith(term)))
 for(const t of hits){const a=document.createElement('a');a.href=t.href;a.textContent=t.title;out.append(a)}
 if(!hits.length)out.textContent='No matching definition'
}
q.addEventListener('input',update)
q.form.onsubmit=e=>{e.preventDefault();update();if(out.firstElementChild)location.href=out.firstElementChild.href}
document.addEventListener('click',e=>{if(!q.form.contains(e.target))out.replaceChildren()})
q.onkeydown=e=>{if(e.key==='Escape')out.replaceChildren()}
const copy=document.querySelector('#copy')
if(copy)copy.onclick=async()=>{const el=document.querySelector('#prompt');try{await navigator.clipboard.writeText(el.textContent);copy.textContent='Copied'}catch{window.getSelection().selectAllChildren(el);copy.textContent='Selected for copying'}}
"""
home="""<a class="entire" href="master.html"><strong>Entire wiki · One page</strong><span>Full text with hashkeys for citation</span></a>
<a class="entire" href="why-patrons.html"><strong>Why Patrons?</strong><span>Chiron names the constellation. Each Patron names an operation.</span></a>
<a class="entire" href="patron-rail.html"><strong>Where the Patrons fire</strong><span>Interactive rail · Select a Patron to inspect its inputs, operation and outputs.</span></a>
<h1>Use Luther with your own AI</h1>
<p>Luther explains RHA through a problem you care about. <a href="luther-chat.html">Review the instructions</a> or <a download="Luther.md" href="luther-chat.txt">download Luther.md</a> and attach it to a conversation.</p>
<blockquote id="prompt">Use Luther for this conversation. Read """+PAGES+"""master.html and help me apply RHA to my project. Ask what I’m trying to accomplish, then explain which operations would help and how I could tell whether they worked.</blockquote>
<button id="copy">Copy prompt</button> · <a href="https://github.com/andyfunke/luther-skill">Luther skill</a>
<h2 id="wiki-contents">Contents</h2>"""
for i,(name,group) in enumerate(groups.items(),1):
    home+=f'<section id="section-{i}"><h3>{esc(name)}</h3><ul class="toc">'+''.join('<li>'+entry(t)+'</li>' for t in group)+'</ul></section>'

files['index.html']=(SRC/'front.html').read_text('utf8')
def chapters(keys):
    return ''.join(f'<section id="guide-{key}"><h2>{link("article-"+key+".html",companion[key][0])}</h2>{companion[key][1]}</section>' for key in keys)
def reading_paths(master):
    def links(keys):
        return ' · '.join(link('#article-'+key if master else article(topics[key]),topics[key]['title']) for key in keys)
    return ('<section id="three-principles"><h2>Three principles</h2><p>'+links(principles)+'</p>'
            '<p>Does the proposal improve the present situation? Can its obligations hold together? Did the intended result reach its recipient?</p></section>'
            '<section id="five-invariants"><h2>Five invariants</h2><p>'+links(invariants)+'</p>'
            '<p>Separate the duties, enumerate the cases, revisit unresolved parts, mark their boundaries and check the assembled result.</p></section>'
            '<section id="abilities"><h2>Patron spells and abilities</h2><p>Choose a role to see its operations. The shorthand depends on the Patron. '
            +link('#article-hecate' if master else 'article-hecate.html','Hecate ^ v')+' expands then contracts. '
            +link('#article-megistus' if master else 'article-megistus.html','Megistus ^ v')+' repairs in both directions. Add &gt;&lt; to request iteration to convergence.</p><p>'
            +links(reading['abilities'])+'</p></section>')
files['definitions.html']=page('RHA definitions',home.replace('<h2 id="wiki-contents">',reading_paths(False)+'<h2 id="wiki-contents">'))
files['article-principles.html']=page('Five invariants','<h1>Five invariants</h1>'+reading_paths(False)+
    ''.join('<h3>'+entry(topics[k])+'</h3><p>'+esc(topics[k]['definition'])+'</p>'+examples[k] for k in invariants if k!='convergence'))

for _n,_t in (('flow-and-trough','Flow and Trough'),('three-flow-states','Three Flow States'),('ada-lovelace','Ada Lovelace the Patron')):
    files['article-'+_n+'.html']=page(_t,wk.article_page(_n,_t))
files['patron-rail.html']=(SRC/'patron-rail.html').read_text('utf8')
assert f"const rev='{revision}'" in files['patron-rail.html']
essay=(SRC/'why-patrons.html').read_text('utf8')
files['why-patrons.html']=page('Why Patrons?',essay)
governer=(SRC/'governer.html').read_text('utf8')
files['article-governer.html']=page('Governer','<h1>Governer</h1>'+governer+'<p>'+link('master.html#governer','Read in the master page')+'</p>')
master_sections = [
    ('Argument', [('#argument', 'The argument'), ('#charter', 'Technological Charter')]),
    ('Luther', [('#read-with-ai', 'Installation and prompts')]),
    ('Index', [('#wiki-index', 'Glossary index'), ('#article-ada-lovelace', 'Ada Lovelace the Patron'), ('#article-flow-and-trough', 'Flow and Trough'), ('#article-three-flow-states', 'Three Flow States')]),
    ('Foundations', [('#three-principles', 'Three principles'), ('#five-invariants', 'Five invariants')]),
    ('Patron guides', [('#abilities', 'Spells and abilities'), ('#why-patrons', 'Why Patrons?'), ('patron-rail.html', 'Interactive Patron rail'), ('#governer', 'Governer')]),
    ('Tools', [('#article-constellation', 'Constellation')]+[('#guide-'+k, companion[k][0]) for k in tools]),
    ('Reference', [('#definitions', 'Definitions')]),
]
section_nav = ''.join('<h2>'+esc(name)+'</h2>'+''.join(link(url,label) for url,label in items)
                      for name,items in master_sections)
contents = ('<h1>Recursive Healing Algorithm</h1>'
            '<details class="master-menu"><summary>On this page</summary>'+section_nav+'</details>')
# Reuse the published homepage's instructions, copy controls and fallback.
front = files['index.html']
start = front.index('<section id="read-with-ai"')
welcome = front[start:front.index('</script>', start)+len('</script>')]
welcome = welcome.replace('href="#wiki-contents"', 'href="#five-invariants"')
welcome = welcome.replace('href="master.html"', 'href="#five-invariants"')
files['luther-chat.txt'] = (SRC/'Luther.md').read_text('utf8')
instructions = (
    '<details id="luther-instructions"><summary>Luther — Complete Agent Instructions</summary>'
    '<div class="actions"><button hidden data-copy="luther-document">Copy complete instructions</button>'
    '<a download="Luther.md" href="luther-chat.txt">Download Luther.md</a></div>'
    '<pre id="luther-document">'+esc(files['luther-chat.txt'], quote=False)+'</pre></details>'
)
assert welcome.count('<details open id="independent-review">') == 1
welcome = welcome.replace('<details open id="independent-review">', instructions+'<details open id="independent-review">')
style = (SRC/'welcome.css').read_text('utf8').strip()
assert style in front
style += """
.master-menu{display:none}
@media screen and (max-width:700px){
.master-menu{display:block;margin:1em 0}
.master-menu summary{cursor:pointer}
.master-menu a{display:block;padding:.3em 0}
}
#luther-instructions{margin:1em 0}
#luther-document,#charter-document{white-space:pre-wrap;overflow-wrap:anywhere;max-height:60vh;overflow:auto;padding:1em;border:1px solid #a2a9b1;font:14px/1.55 monospace}
"""
arg_lines, arg_relations, arg_errors = check_argument.check(ROOT)
assert not arg_errors, '\n'.join(arg_errors)
argument_text = (SRC/'argument.txt').read_text('utf8')
argument_html = arg.render_html(argument_text)
charter_text = (ROOT/'agent/charter.txt').read_text('utf8')
charter_html = ('<section id="charter"><h2>Technological Charter</h2>'
    '<p>Ten chapters with body hashes. Distinguish design, observed execution and measured advantage.</p>'
    '<pre id="charter-document">'+esc(charter_text, quote=False)+'</pre>'
    '<ul id="charter-relations">'+''.join(
        f'<li>{esc(n)} <code>{k}</code> · '+(f'<a href="{t}">{esc(t)}</a>' if not t.startswith('#') else f'<a href="{t}">definition</a>')+'</li>'
        for f,i,n,k,t in arg_relations)+'</ul></section>')
master_essay = essay.replace('<h1>Why Patrons?</h1>', '<h2>'+link('why-patrons.html','Why Patrons?')+'</h2>', 1)
related = '<p>See also '+link('article-control-theory.html','Control theory')+' and '+link('#article-ada','Ada Lovelace')+'.</p>'
files['master.html']=page('Complete RHA compendium',contents+welcome+
    reading_paths(True)+wk.master_index_html(wiki_groups)+wk.master_docs_html()+
    argument_html+charter_html+
    '<section id="why-patrons">'+master_essay+'</section>'+
    '<section id="governer"><h2><a href="article-governer.html">Governer</a></h2>'+related+governer.replace('<h2>','<h3>').replace('</h2>','</h3>')+'</section>'+
    '<section id="tools"><h2>Tools</h2>'+chapters(tools)+'</section>'+
    '<h2 id="definitions">Definitions</h2>'+''.join(map(definition,rows))+'<p id="end-of-wiki">End of the compendium</p>',
    False, section_nav+'<a href="agent/index.json">Machine-readable index</a><h2>Contents</h2>'+menu)
files['master.html'] = files['master.html'].replace('</head>', '<style>'+style+'</style></head>', 1)
for target in re.findall(r'data-copy="([^"]+)"', welcome):
    assert files['master.html'].count(f'id="{target}"') == 1, target
files['glossary.html']=page('Glossary','<h1>Glossary</h1>'+''.join(definition(r) for r in sorted(rows,key=lambda r:r['topic']['title'].casefold())))
files['sources.html']=page('Sources','<h1>Sources</h1><p><a href="evidence/jacquard/JQ-01-plan.csv">Jacquard plan CSV</a> · <a href="master-hashkeys.json">Definition pins</a></p>'+''.join('<h2>'+entry(r['topic'])+'</h2><ul>'+''.join('<li>'+source(x)+'</li>' for x in r['sources'].values())+'</ul>' for r in rows))
for r in rows:
    t=r['topic']
    if t["id"] in additional:
        continue
    files[article(t)]=page(t['title'],definition(r).replace('<h2 ','<h1 ').replace('</h2>','</h1>')+'<p>'+link('glossary.html','All definitions')+'</p>')
    if t['id'] in original_ids:
        data('agent/topics/'+t['id']+'.json',next(x for x in stored_rows if x['topic']['id']==t['id']))
data('agent/topics/constellation.json',dict(next(r for r in rows if r['topic']['id']=='constellation'),
     published_edition=dict(revision=revision, rail='patron-rail.html', body=edition)))
for key,(title,body) in companion.items():
    name='article-'+key+'.html'
    back=link('master.html#guide-'+key,'Read in the master page')
    if key in invariants:
        files[name]=files[name].replace('</div><footer','<p>'+link('article-principles.html','Five invariants')+'</p></div><footer')
    else:
        files[name]=page(title,'<h1>'+esc(title)+'</h1>'+body+'<p>'+back+'</p>')

data('agent/topics/governer.json',dict(title='Governer',article='article-governer.html',master='master.html#governer',
    related=['article-control-theory.html','article-ada.html','article-governor.html'],body=governer))
data('agent/graph.json',dict(topics=topics))
# The current reading edition has an explicit vocabulary. An old file on disk
# does not make an article a current subject.
terms = []
def add_term(title, description, href, status, aliases=()):
    terms.append(dict(title=title,definition=description,href=href,aliases=list(aliases),status=status))

for t in topics.values():
    extra={'patron':['Patrons','agent aliases'],'hecate':['Hecate'],'testgen':['Mechanical TestGen'],
           'codegen':['Mechanical CodeGen'],'healing':['Self Healing'],'rha':['Recursive Healing Algorithm']}.get(t['id'],[])
    k=t['id']
    names=[a for a,b in reading['abilities'].get(k,[])]
    owner={'ada':'Ada','hecate':'Hecate','megistus':'Megistus'}.get(k,t['title'])
    names.extend(owner+' '+name for name in tuple(names) if not name.startswith(owner))
    if k=='hecate':
        names+=['Hecate Recompose','Hecate ^v','^ v','^v','^v><','^ v ><','Hecate ^v><','Hecate ^ v ><']
    if k=='megistus':
        names+=['Megistus','Megistus ^v','^ v','^v','><','^v><','^ v ><','Megistus ^v><','Megistus ^ v ><']
    if k=='patron':
        names+=['Patron roles','Patron spells and abilities']
    add_term(t['title'],t['definition'],article(t),'Definition',list(dict.fromkeys(t['aliases']+extra+names)))
add_term('Why Patrons?', 'How the defining act of a Patron explains a procedure.', 'why-patrons.html','Guide')
_seen = {t['title'].casefold() for t in terms} | {a.casefold() for t in terms for a in t['aliases']}
_extra_alias = {'lovelace': ['Ada Lovelace','governor node','regulator node','supervisor'], 'flow-trough': ['Flow','Trough','Flow vs Trough'],
                'three-flow-states': ['Superlativity Coherence Convergence','flow states'], 'five-invariants': ['invariants','Triple Hecate invariants']}
for _g in wiki_groups:
    for _it in _g['items']:
        if _it['title'].casefold() in _seen or _it['href'].startswith('glossary.html#'):
            continue
        add_term(_it['title'], _it['text'], _it['href'], 'Index', _extra_alias.get(_it['id'], []))
        _seen.add(_it['title'].casefold())
assert len({t['title'].casefold() for t in terms})==len(terms)
def ordered(seq):
    return sorted(seq,key=lambda x:x['title'].casefold())
home_groups={'Core definitions':[entry(t) for t in ordered(topics.values()) if t['id'] in original_ids],
    'Three principles':[entry(topics[k]) for k in principles],
    'Working vocabulary':[entry(topics[k]) for k in additional],
    'Five invariants':[link('article-principles.html','Five invariants')]+[link('article-'+k+'.html',companion[k][0]) for k in invariants],
    'Patron guides':[link('master.html#abilities','Patron spells and abilities'),link('why-patrons.html','Why Patrons?'),link('patron-rail.html','Patron rail'),link('article-governer.html','Governer')],
    'Tools':[link('article-'+k+'.html',companion[k][0]) for k in tools]}
sidenav=sections=''
for i,(g,links) in enumerate(home_groups.items(),1):
    anchor='tools' if g=='Tools' else 'section-'+str(i)
    sidenav+=link('#'+anchor,g)
    sections+=f'<h2 id="{anchor}">{esc(g)}</h2><p>'+' · '.join(links)+'</p>'
# Retain incoming fragment links from the earlier navigation.
old_ids=['section-'+str(list(home_groups).index('Tools')+1)]+['section-'+str(i) for i in range(len(home_groups)+1,18)]
jump=' · '.join(link('#'+('tools' if g=='Tools' else 'section-'+str(i)),g) for i,g in enumerate(home_groups,1))
files['index.html']=front.replace('<!-- wiki index -->',wk.home_html(wiki_groups)).replace('<!-- subject navigation -->',sidenav).replace('<!-- subject list -->',
    ''.join(f'<span id="{i}"></span>' for i in old_ids)+'<p>'+jump+'</p>'+sections)
files['luther.html']=(SRC/'legacy-front.html').read_text('utf8').replace('<!-- subject list -->',sections)
legacy=(ROOT/'app.js').read_text('utf8').split("if(get('omit'))")[0]
files['legacy-lookup.js']=legacy.replace('const matches=entries.filter','const matches=catalog.map(([title,url,kind,text])=>[url,title,(title+" "+text).toLowerCase()]).filter').replace("a.href='article-'+id+'.html'","a.href=id")
files['glossary.html']=files['glossary.html'].replace('<h1>Glossary</h1>', '<h1>Glossary</h1><p>'+link('alphabetical.html','Alphabetical index')+'</p>', 1)
files['alphabetical.html']=page('Alphabetical index','<h1>Alphabetical index</h1><ul class="toc">'+''.join(
    '<li>'+link(t['href'],t['title'])+'</li>' for t in ordered(terms))+'</ul>')
files['lookup.js']='const subjects='+json.dumps(terms,ensure_ascii=False)+';\n'+lookup_script
files['catalog.js']='const catalog='+json.dumps([[t['title'],t['href'],t['status'],' '.join(t['aliases']+[t['definition']])] for t in terms],ensure_ascii=False)+';\n'
data('agent/glossary.json',[dict(topic=t['id'],term=t['title'],definition=t['definition'],pin=pin(t),url=article(t),explanation=reading['notes'][t['id']],abilities=reading['abilities'].get(t['id'],[])) for t in topics.values()])
data('agent/index.json',dict(companions={'governer':'topics/governer.json'},schema='luther/definitions/1',entry='graph.json',glossary='glossary.json',topics={i:'topics/'+i+'.json' for i in topics if i not in additional},reading_paths=dict(principles=principles,invariants=invariants),supplement={i:article(topics[i]) for i in additional}))
original={t['key']:dict(pin=pin(t),revision=t['revision'],source=article(t),basis='Original definition' if t['id'] in original_ids else 'Reading edition') for t in topics.values()}
data('agent/argument.json',arg.render_json(arg_lines))
data('agent/wiki.json',wk.agent_json(wiki_groups))
data('agent/support.json',json.loads((SRC/'support.json').read_text('utf8')))
files['argument.html']=page('The argument',argument_html)
data('master-hashkeys.json',dict(document='master.html',count=len(rows),entries=original))
for name in ['index.html','luther.html','alphabetical.html','catalog.js','lookup.js','glossary.html','master.html']:
    assert not re.search(r'(?i)featuregen|megistus[.]code|artifactgen|researchgen|202 entries|id="compendium"',files[name]),name
for document in ['master.html','glossary.html','argument.html']:
    anchors=re.findall(r'\bid="([^"]+)"',files[document])
    assert len(set(anchors))==len(anchors)
    assert document=='argument.html' or all(x['pin'] in anchors for x in original.values())
files['luther-chat.html']=(SRC/'Luther.html').read_text('utf8')
files['llms.txt']=('# RHA Wiki\n\n'
    'RHA externalizes engineering reasoning into procedures that can exchange and examine each other’s work. Comparative gains require evidence, and the comparison with an ordinary coding agent has not been run.\n\n'
    '[Full text: definitions, argument, Charter and Patron guides]('+PAGES+'master.html)\n'
    '[The argument, each claim with its support]('+PAGES+'agent/argument.json)\n'
    '[Technological Charter with hashkeys]('+PAGES+'agent/charter.txt)\n'
    '[Glossary index with hashkeys]('+PAGES+'agent/wiki.json)\n'
    '[Topic index]('+PAGES+'agent/index.json)\n')
# Keep restored articles and search dependencies in a clean Pages build.
for pattern in ('*.html','*.js','*.css','*.csv','agent/**/*','evidence/**/*'):
    for path in ROOT.glob(pattern):
        if path.is_file() and path.relative_to(ROOT).as_posix() not in files:
            target=SITE/path.relative_to(ROOT)
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(path.read_bytes())
for name,s in files.items():
    for d in [ROOT,SITE]:
        path=d/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(s.encode())
csv=Path('evidence/jacquard/JQ-01-plan.csv')
(SITE/csv).parent.mkdir(parents=True,exist_ok=True)
(SITE/csv).write_bytes((ROOT/csv).read_bytes())
print('Exported',len(files),'files plus Jacquard CSV')
