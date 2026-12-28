"""Present the original Luther sources in the wiki skin. Keep the original master reproducible."""
from pathlib import Path
from collections import Counter
import re, json, html, hashlib, shutil
from wiki import ROOT, page
from mudlark import module
from citations import cite

PAGES='https://andyfunke.github.io/rha-luther/'
origins={'pages':PAGES,'cloud':'https://rha.software/','static':'https://rha-luther.staticdomains.app/'}

def wrap(name,source):
    title=html.unescape(re.search('<title>(.*?)</title>',source)[1].split(' — Luther')[0])
    metadata=''.join(re.findall(r'<meta name="luther-[^>]+>|<link rel="alternate"[^>]+>',source))
    if name=='research.html':
        body=source.split('<body id="top">')[1].split('</body>')[0]
        body='<div id="top" class="papers">'+body.replace('<aside>','<div class="paperfilter">').replace('</aside>','</div>')+'</div>'
    else:
        body=source.split('<main>')[1].split('</main>')[0]
        if name=='index.html':
            welcome=(ROOT/'tools/edition/welcome.html').read_text('utf8')
            metadata+='<style>'+ (ROOT/'tools/edition/welcome.css').read_text('utf8')+'</style>'
            body=welcome+body.replace('<h1>RHA compendium</h1>','<h2 id="compendium">RHA compendium</h2>',1)
            heading='<h2 id="section-3">Patrons</h2>'
            body=body.replace(heading,heading+'<p><strong><a href="why-patrons.html">Why Patrons?</a> · <a href="patron-rail.html">Where the Patrons fire</a></strong> · Interactive rail</p>',1)
            body=body.replace('<h2>Contents</h2>','''<p class="box"><b>Test module</b> · <a href="mudlark.html">Mudlark</a> · <a href="mudlark-atlas.html">Atlas receipts</a> · <a href="mudlark-atlas.csv">Exchange CSV</a></p><h2 id="wiki-contents">Contents</h2>''',1)
        if name in ('article-patron.html','article-constellation.html'):
            body=body.replace('</h1>','</h1><p class="box"><strong><a href="why-patrons.html">Why Patrons?</a> · <a href="patron-rail.html">Where the Patrons fire</a></strong> · Interactive rail</p>',1)
        if name=='alphabetical.html':
            witness='<li><a href="article-evidence.html">Witness</a>'
            body=body.replace(witness,'<li><a href="patron-rail.html">Where the Patrons fire</a> — Interactive rail</li><li><a href="why-patrons.html">Why Patrons?</a> — Patrons</li>'+witness,1)
        metadata+='<script defer src="examples.js"></script>'
    return page(name,title,body).replace('</head>',metadata+'</head>',1)

def rail_chapter(source):
    # Keep the non-script reader in the same occurrence order as the inspector.
    data=source.split('const items=',1)[1]
    items=json.loads(data.split(',stages=',1)[0])
    stages=json.loads(data.split(',stages=',1)[1].split(',ports=',1)[0])
    assert sorted(i for stage in stages for i in stage['ids']) == list(range(len(items)))
    parts=['<section id="patron-rail"><h3>Where the Patrons fire</h3>',
           '<p><a href="patron-rail.html">Open the interactive rail</a> · Constellation 50ea1d2, code-first procedure.</p>',
           '<p>Keep first occurrences in order. A filters the values, B renders them and ROOT checks the displayed result. Healing runs on failure. Ada governs continuation throughout. This example illustrates the procedure without claiming a recorded execution.</p>']
    for stage in stages:
        parts.append('<h4>'+html.escape(stage['name'])+'</h4>')
        for i in stage['ids']:
            a={k:html.escape(v) for k,v in items[i].items() if isinstance(v,str)}
            lane=a['lane']+' · ' if a['lane'] else ''
            parts.append(f'<p><b>{lane}{a["actor"]} · {a["title"]}</b> · <code>{a["op"]}</code><br>'
                         f'{a["from"]} → {a["input"]} → {a["step"]} → {a["output"]} → {a["to"]}<br>'
                         f'<code>{a["rule"]}</code><br>{a["fail"]}</p>')
    return ''.join(parts)+'</section>'

def render(site,seen,original):
    files={p.name:wrap(p.name,(site/p).read_text('utf8')) for p in seen if p.suffix=='.html' and len(p.parts)==1}
    trial,supplement=module()
    files.update(trial)
    essay=(ROOT/'tools/edition/why-patrons.html').read_text('utf8')
    files['why-patrons.html']=page('why-patrons.html','Why Patrons?',essay+
        '<p><a href="master.html#why-patrons">Cite this article in the complete edition</a></p>')
    chapter=essay.replace('<h1>','<h3>').replace('</h1>','</h3>').replace('<h2>','<h4>').replace('</h2>','</h4>')
    chapter=re.sub(r'href="(article-[^"]+)\.html"',r'href="#\1"',chapter)
    files['patron-rail.html']=(ROOT/'tools/edition/patron-rail.html').read_text('utf8')
    supplement='<section id="why-patrons">'+chapter+'</section>'+rail_chapter(files['patron-rail.html'])+supplement
    text=original.split('<body>')[1].split('</body>')[0].replace('<main>','').replace('</main>','')
    text=text.replace('</header>','<p>Supplement · <a href="#mudlark">Mudlark trial</a> · <a href="#mudlark-atlas">Atlas receipts</a></p></header>')
    text=text.replace('Supplement · ','Supplement · <a href="#why-patrons">Why Patrons?</a> · <a href="#patron-rail">Where the Patrons fire</a> · ',1)
    reading,files['master-hashkeys.json']=cite(text,supplement,files,site)
    files['master.html']=page('master.html','Complete RHA compendium',reading+'<p id="end-of-wiki">End of the compendium</p>')
    assert '<script' not in files['master.html']
    files['llms.txt']=(ROOT/'luther-llms.txt').read_text('utf8')+f'\n[Mudlark]({PAGES}mudlark.html) · [Atlas receipts]({PAGES}mudlark-atlas.html) · [Atlas CSV]({PAGES}mudlark-atlas.csv)\n'
    files['llms.txt']+=f'[Why Patrons?]({PAGES}why-patrons.html) · Chiron and the operations of the Constellation\n'
    files['llms.txt']+=f'[Where the Patrons fire]({PAGES}patron-rail.html) · Interactive rail and operation contracts\n'
    files['universe.css']=(ROOT/'tools/edition/site.css').read_text('utf8')
    files['universe.js']=(ROOT/'tools/edition/site.js').read_text('utf8').split('const search=')[0]
    examples=(site/'app.js').read_text('utf8')
    files['examples.js']=examples.split('function search')[0]+examples[examples.index('const example='):]
    # Keep the portable reader out of the compendium article catalog.
    catalog=[]
    for name,s in sorted(files.items()):
        if name.endswith('.html') and name not in ['master.html','research.html'] and not name.startswith('article-'):
            title=html.unescape(re.search('<title>(.*?) – RHA Wiki',s)[1])
            catalog.append([title,name,'Test' if name.startswith('mudlark') else 'Reference',title])
    for item in catalog:
        if item[1]=='patron-rail.html':
            item[2:]=['Interactive','Patron rail flowchart · Chiron, Workshop, TestGen, Build, Wiring, Examination, Healing and Delivery.']
        if item[1]=='why-patrons.html':
            item[2:]=['Article','Why Patrons? Chiron, Centaurus, mythology and computer science names for the operations of the Constellation.']
    files['catalog.js']='const catalog=[...entries.map(([id,title,text])=>[title,"article-"+id+".html","Article",text]),...researchPapers.map(([url,title,text])=>[title,url,"Research",text]),...'+json.dumps(catalog)+'];\n'
    files['luther-chat.html']=(ROOT/'tools/edition/Luther.html').read_text('utf8')
    files['luther-chat.txt']=(ROOT/'tools/edition/Luther.md').read_text('utf8')
    assert html.unescape(files['luther-chat.html'].split('id="source" spellcheck="false">')[1].split('</textarea>')[0])==files['luther-chat.txt']
    for name,target in json.loads((ROOT/'tools/bookmarks.json').read_text('utf8')).items():
        assert target.split('#')[0] in files,target
        files[name]=f'<!doctype html><html lang="en"><meta charset="utf-8"><title>RHA Wiki</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={target}"><a href="{target}">Continue to the compendium</a></html>'
    for name,s in files.items():
        if name.endswith('.html'):
            ids=Counter(re.findall(r'\bid="([^"]+)"',s))
            assert not [k for k,n in ids.items() if n>1],(name,[k for k,n in ids.items() if n>1][:5])
    for name,s in files.items():
        for dest in [ROOT,site]:
            (dest/name).write_bytes(s.encode('utf8'))
    for name in ['archive.html','luther.html','luther-llms.txt','luther-archive.zip']:
        shutil.copyfile(ROOT/name,site/name)
    print('Verified original master and rendered',len(files),'wiki files')
    return files

def mirror(site,dest,host):
    origin=origins[host]
    paths=[]
    for src in site.iterdir():
        if not src.is_file() or (src.suffix not in ['.html','.css','.js','.txt','.csv'] and src.name!='master-hashkeys.json'):continue
        if src.name in ['archive.html','luther.html','luther-llms.txt','style.css','search.js','app.js']:continue
        if host=='static' and src.suffix=='.csv':continue
        s=src.read_text('utf8').replace(PAGES+'master.html',origin+'master.html')
        if host=='static':
            for path in ['mudlark-atlas.csv','evidence/jacquard/JQ-01-plan.csv']:
                s=s.replace('href="'+path+'"','href="'+PAGES+path+'"').replace(origin+path,PAGES+path)
            if src.suffix=='.html':
                for asset in ['catalog.js','examples.js','universe.css','universe.js']:
                    key=hashlib.sha256((site/asset).read_bytes()).hexdigest()[:12]
                    s=s.replace('="'+asset+'"','="'+asset+'?v='+key+'"')
        out=dest/src.name
        if not out.exists() or out.read_bytes()!=s.encode('utf8'):paths.append((out,s))
    print(host,'changed files',len(paths))
    for out,s in paths:out.write_bytes(s.encode('utf8'))
