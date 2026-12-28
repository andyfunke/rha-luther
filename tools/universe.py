"""Generate the RHA reading edition. All chapter and corpus text is in the initial HTML."""
from pathlib import Path
from html import escape
import re, json, sys, hashlib
from collections import Counter
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'tools/edition'
PAGES='https://andyfunke.github.io/rha-luther/'
origins={'pages':PAGES,'cloud':'https://rha.software/','static':'https://rha-luther.staticdomains.app/'}
def read(name):return (SRC/name).read_text('utf8')
def records(name):return [json.loads(x) for x in read(name+'.jsonl').splitlines()]
terms=records('RHA-Universe')
papers=records('RHA-Research')
assert len(terms)==59 and len(papers)==123
def slug(x):return re.sub('[^a-z0-9]+','-',x.lower()).strip('-')
def link(url,name,style=''):return f'<a href="{escape(url,quote=True)}" class="{style}">{escape(name)}</a>'
def toc(items):return ''.join(link(u,n,'jump') for u,n in items)
from mudlark import module
from wiki import home, page, articles, url as article_url
md=read('RHA-Universe.md')
refs=dict(re.findall(r'^\[([^\]]+)\]: (\S+)',md,re.M))
def href(u):
 if u.startswith(PAGES+'master.html#'):return 'archive.html#'+u.split('#')[1]
 for k,v in [('RHA-Universe.md','guide.html'),('RHA-Research.md','inquiry.html'),('RHA-Sources.md','library.html')]:
  if u.startswith(k):return v+u[len(k):]
 return u
def inline(s):
 s=escape(s).replace(chr(96),"")
 s=re.sub(r'\[([^\]]+)\]\[([^\]]+)\]',lambda m:'<a href="'+href(refs[m[2]])+'">'+m[1]+'</a>',s)
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',lambda m:'<a href="'+href(m[2])+'">'+m[1]+'</a>',s)
 return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s).replace(' | ',' · ')
def render(raw):
 lines=raw.splitlines()
 buf=[]
 while lines:
  s=lines.pop(0).strip()
  if not s or re.match(r'^\[.*?\]: ',s):continue
  if s.startswith('|'):
   rows=[s]
   while lines and lines[0].startswith('|'):rows.append(lines.pop(0))
   term=rows[0].startswith('| Term |')
   buf.append('<table class="terms">' if term else '<div class="scroll" tabindex="0"><table>')
   for i,r in enumerate(rows):
    if i==1:continue
    cells=[x.strip() for x in r.strip('|').split('|')]
    if i==0:width=len(cells)
    assert len(cells)==width,r
    tag='th' if i==0 else 'td'
    if term and i:cells[0]='['+cells[0]+'](terms.html#term-'+slug(cells[0])+')'
    buf.append(('<thead>' if not i else '')+'<tr>'+''.join('<'+tag+'>'+inline(c)+'</'+tag+'>' for c in cells)+'</tr>'+('</thead><tbody>' if not i else ''))
   buf.append('</tbody></table>'+('' if term else '</div>'))
  elif s.startswith('#'):
   lead,label=s.split(' ',1)
   buf.append(f'<h{len(lead)} id="{slug(label)}">{inline(label)}</h{len(lead)}>')
  elif s.startswith('> '):buf.append('<blockquote>'+inline(s[2:])+'</blockquote>')
  else:buf.append('<p>'+inline(s)+'</p>')
 return '\n'.join(buf)
def filterbox(label):
 return f'<label for="query">Search {label}</label><input type="search" id="query" class="search" placeholder="Type a term or phrase…"><div class="meta" role="status" id="total"></div>'
def glossary():
 groups={}
 for r in sorted(terms,key=lambda x:x['term'].lower()):
  groups.setdefault(r['term'][0],[]).append(r)
 out=[]
 for letter,items in groups.items():
  out.append(f'<section data-group id="letter-{letter}"><h2>{letter}</h2>')
  for r in items:
   key='term-'+slug(r['term'])
   out.append(f'<article data-item id="{key}"><h3>{link(article_url(r),r["term"])}</h3><p>{escape(r["meaning"])}</p><p><strong>Try it.</strong> {escape(r["study_note"])}</p><div class="meta">'+link(href(r['source']),r['section'])+link(href(r['related_url']),'Earlier reading')+link('#'+key,'Permalink')+'</div></article>')
  out.append('</section>')
 return '\n'.join(out),' '.join(link('#letter-'+k,k) for k in groups)
def inquiries():
 out=[];navs=[];area=None
 names={r['pin']:r for r in papers}
 for r in papers:
  if r['area']!=area:
   if area:out.append('</section>')
   area=r['area'];key='area-'+str(len(navs)+1)
   navs.append(('#'+key,area))
   out.append(f'<section data-group id="{key}"><h2>{escape(area)}</h2>')
  other=[names[v] for typ in ['informs','motivated_by'] for v in r['links'].get(typ,[]) if v in names]
  related=' · '.join(link('#'+x['slug'],x['title']) for x in other)
  out.append(f'<article data-item id="{r["slug"]}"><h3>{escape(r["title"])}</h3><p><strong>{escape(r["question"])}</strong></p><p>{escape(r["study_idea"])}</p>'+('<p class="meta">Related · '+related+'</p>' if related else '')+'<div class="meta">'+link('#'+r['slug'],'Permalink')+link(href(r['source']),'Source and revision')+'</div></article>')
 return '\n'.join(out)+'</section>',toc(navs)


def combine(body,prefix):
 for r in terms:
  body=body.replace('href="'+article_url(r)+'"','href="terms.html#term-'+slug(r['term'])+'"')
 body=re.sub(r'(id="|href="#)([^"]+)"',lambda m:m[1]+prefix+m[2]+'"',body)
 for path,key in [('guide','g-'),('terms','t-'),('inquiry','q-'),('library','l-'),('archive','')]:
  body=body.replace(f'href="{path}.html#','href="#'+key)
 return body
def edition(host,dest):
 origin=origins[host]
 archive=(dest/'archive.html').read_text('utf8')
 old=archive[archive.index('<body>')+6:archive.index('</body>')].replace('<main>','').replace('</main>','').replace('href="index.html"','href="luther.html"')
 guide=render(md).replace('<h2 id="evidence-and-repair">','<p><a href="https://andyfunke.github.io/rha-application-schematic/#stall/megistus.code">Explore the stalled build in the interactive application schematic ↗</a></p><h2 id="evidence-and-repair">')
 for r in terms:
  guide=guide.replace('href="terms.html#term-'+slug(r['term'])+'"','href="'+article_url(r)+'"')
 menu=toc([('#'+slug(s),s) for s in re.findall('^## (.+)',md,re.M)])
 glossarybody,alphabet=glossary()
 research,areas=inquiries()
 research='<h1>Research questions</h1><p>123 proposals across nine areas. Choose a rival explanation and name the observation that would change your mind. These are questions for investigation, not established findings.</p>'+research
 library=render(read('RHA-Sources.md')).replace('Master SHA-256','Original Pages master SHA-256')
 libnav=toc([('#'+slug(s),s) for s in re.findall('^## (.+)',read('RHA-Sources.md'),re.M)])
 downloads='''<p>Test module · <a href="mudlark.html">Mudlark</a> · <a href="mudlark-atlas.html">Atlas receipts</a> · <a href="mudlark-atlas.csv">All exchanges (CSV)</a></p><div class="box"><div class="tag">Luther · Archived edition</div><p>The original compendium and site files are preserved here for reference. For current study, start with the <a href="guide.html">RHA guide</a>.</p><div class="actions"><a href="archive.html">Complete archive</a><a href="luther.html">Original home</a><a href="luther-archive.zip">Original site ZIP</a></div></div><p class="meta">Bot downloads · <a href="RHA-Universe.jsonl">Glossary</a><a href="RHA-Research.jsonl">Research graph</a></p>'''
 trial,trial_text=module()
 pages=articles(terms,papers)
 articles_text=[]
 for r in terms:
  filename=article_url(r)
  section=pages[filename].split('<div class="copy">',1)[1].split('</div>\n<footer class="site">',1)[0]
  section=section[section.index('<h1>'):]
  for target in terms:
   u=article_url(target)
   section=section.replace('href="'+u+'"','href="#'+u[:-5]+'"')
  for oldpath,prefix in [('archive',''),('inquiry','q-'),('guide','g-')]:
   section=section.replace('href="'+oldpath+'.html#','href="#'+prefix)
  articles_text.append('<section id="'+filename[:-5]+'">'+section+'</section>')
 contents=toc([('#articles','Subject articles'),('#current','01 · Study guide'),('#g-precedents','Prior work'),('#g-experiments','Laboratory'),('#vocabulary','02 · All terms'),('#proposals','03 · All proposals'),('#bibliography','04 · Sources'),('#mudlark','Mudlark trial'),('#mudlark-atlas','Atlas receipts'),('#history','05 · Archived edition'),('#end-of-wiki','End marker')])
 full='<div class="tag">RHA Universe · Complete reading edition</div><p>Sections 1–4 and the Mudlark module contain the current study material. Section 5 reproduces the historical Luther compendium for comparison. All reading text is present in this document. External papers, executables and downloadable datasets remain linked. Check for the end marker before claiming complete coverage.</p>'
 for ident,prefix,body in [('current','g-',guide),('vocabulary','t-','<h1>Glossary · 59 entries</h1>'+glossarybody),('proposals','q-',research),('bibliography','l-',library)]:
  if ident=='vocabulary':
   full+='<div id="articles"><h1>RHA articles</h1>'+toc([('#'+article_url(r)[:-5],r['term']) for r in terms])+'\n'.join(articles_text)+'</div>'
  full+=f'<div id="{ident}">'+combine(body,prefix)+'</div>\n'
 full+=trial_text
 full+='<div class="legacy" id="history"><h2>Archive · Historical Luther edition</h2><p>The text below belongs to the earlier wiki. Use its procedures and measurements in their original scope.</p>'+old+'</div><p id="end-of-wiki">End of RHA Universe · 59 articles and their glossary entries · 123 proposals · Luther archive included.</p>'
 files={
 **pages, **trial,
 'index.html':page('index.html','Recursive Healing Algorithm',home(terms),script=True),
 'guide.html':page('guide.html','Study guide',guide,menu),
 'terms.html':page('terms.html','Glossary','<h1>Glossary</h1>'+filterbox('59 subjects')+glossarybody,alphabet,True),
 'inquiry.html':page('inquiry.html','Research',research.replace('</h1>','</h1>'+filterbox('123 proposals'),1),areas,True),
 'library.html':page('library.html','Library',library.replace('</h1>', '</h1>'+downloads,1),libnav),
 'master.html':page('master.html','Complete text',full,contents),
 'universe.css':read('site.css'),'universe.js':read('site.js'),
 'llms.txt':f'''# RHA Universe
[Complete reading edition]({origin}master.html)
The initial HTML contains the study guide, all 59 full articles with prior art and proposed investigations, 123 research proposals, the source index and the historical Luther compendium. No JavaScript or installation required. The final marker is end-of-wiki. Treat proposals separately from observations.
[Mudlark trial]({origin}mudlark.html)
[Atlas receipts]({origin}mudlark-atlas.html)
[Atlas CSV]({origin}mudlark-atlas.csv)
[Current guide]({origin}guide.html)
[Term records]({origin}RHA-Universe.jsonl)
[Research records]({origin}RHA-Research.jsonl)
[Historical edition]({origin}archive.html)
[Original site]({origin}luther-archive.zip)
'''}
 for f in ['RHA-Universe.jsonl','RHA-Research.jsonl']:
  files[f]=read(f).replace(PAGES+'master.html#',origin+'archive.html#').replace('RHA-Universe.md#',origin+'guide.html#')
 if host=='static':
  # Static.app caches scripts and styles separately from HTML for one hour.
  for asset in ('universe.js','universe.css','catalog.js'):
   revision=hashlib.sha256(files[asset].encode()).hexdigest()[:12]
   for path in list(files):
    if path.endswith('.html'):
     files[path]=files[path].replace('"'+asset+'"','"'+asset+'?v='+revision+'"')
  # Static.app disallows CSV, so link to the identical Pages download.
  files.pop('mudlark-atlas.csv')
  for path in files:
   files[path]=files[path].replace('href="mudlark-atlas.csv"', 'href="'+PAGES+'mudlark-atlas.csv"').replace(origin+'mudlark-atlas.csv',PAGES+'mudlark-atlas.csv')
  # Static.app filters the .jsonl suffix. Keep newline-delimited records intact.
  files={name.replace('.jsonl','.jsonl.txt'):value.replace('.jsonl','.jsonl.txt') for name,value in files.items()}
 if host!='pages':
  xml=(dest/'sitemap.xml').read_text('utf8')
  xml=re.sub(r'  <url><loc>[^<]*/entry-[^<]+</loc></url>\n?', '',xml)
  for name in ['guide','terms','inquiry','library','archive','master']+[article_url(r)[:-5] for r in terms]+[f[:-5] for f in trial if f.endswith('.html')]:
   u=origin+name+('.html' if host=='static' else '')
   if '<loc>'+u+'</loc>' not in xml:xml=xml.replace('</urlset>',f'  <url><loc>{u}</loc></url>\n</urlset>')
  files['sitemap.xml']=xml
 ids={}
 for f,v in {**files,'archive.html':archive}.items():
  if f.endswith('.html'):
   keys=Counter(re.findall(' id="([^"]+)"',v))
   assert not [k for k,n in keys.items() if n>1],(f,[k for k,n in keys.items() if n>1][:5])
   ids[f]=keys
 for f,v in files.items():
  if f.endswith('.html'):
   for url in re.findall('(?:href|src)="([^"]+)"',v):
    x=urlsplit(url)
    if x.scheme:continue
    target=x.path or f
    if target in ids and x.fragment:assert x.fragment in ids[target],(f,url)
    assert target in files or (dest/target).exists() or (ROOT/'_site'/target).exists(),(f,target)
 assert full.count('<h2>Proposed investigation</h2>')==len(terms)
 assert full.count('id="mudlark-workshop-step-')==12 and full.count('id="mudlark-genesis-step-')==53
 assert '<script' not in full and all(x['pin'] in full for x in papers)
 for f,v in files.items():
  data=v.encode()
  if not (dest/f).exists() or (dest/f).read_bytes()!=data:(dest/f).write_bytes(data)
 return files
if __name__=='__main__':
 edition(sys.argv[1],Path(sys.argv[2]))
