"""Generate the RHA reading edition. All chapter and corpus text is in the initial HTML."""
from pathlib import Path
from html import escape
import re, json, sys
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
assert len(terms)==130 and len(papers)==123
def slug(x):return re.sub('[^a-z0-9]+','-',x.lower()).strip('-')
def link(url,name,style=''):return f'<a href="{escape(url,quote=True)}" class="{style}">{escape(name)}</a>'
def toc(items):return ''.join(link(u,n,'jump') for u,n in items)
def nav(file):
 items=[('guide.html','Guide'),('terms.html','Glossary'),('inquiry.html','Research'),('library.html','Library'),('master.html','Read all ↗')]
 return '''<a href="#main" class="skip">Skip to text</a><header class="top"><a class="brand" href="index.html"><svg width="36" height="36" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="20" cy="20" r="18"/><path d="M4 27L19 6l16 20L4 27M10 11l10 23 10-23z"/><circle cx="20" cy="20" r="4" fill="#095645"/></svg> RHA Universe</a><nav class="links">'''+''.join(f'<a href="{u}"'+(' aria-current="page"' if u==file else '')+'>'+n+'</a>' for u,n in items)+'</nav></header>'
def page(file,name,body,side='',script=False):
 if side:body='<div class="reading"><nav aria-label="On this page" class="side"><div class="tag">On this page</div>'+side+'</nav><div class="copy">'+body+'</div></div>'
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(name)} · RHA Universe</title>
<meta name="description" content="Study the Recursive Healing Algorithm through examples, evidence, prior work and research questions."><link rel="stylesheet" href="universe.css">{'<script defer src="universe.js"></script>' if script else ''}</head>
<body><div class="wrap" id="start">{nav(file)}<main id="main">{body}</main>
<footer class="row"><a href="index.html">RHA Universe</a><a href="master.html">Full text for agents</a><a href="archive.html">Luther archive</a><a href="#start">Back to top ↑</a></footer></div></body></html>
'''
def home(origin):
 cards=[('guide.html#foundations','Foundations','What counts as progress? Learn how direction, compatibility and fulfillment differ.'),
 ('guide.html#who-does-what','The Patrons','Follow one disputed charge through the procedures that specify, examine and repair it.'),
 ('guide.html#six-judgments','Six judgments','Test the examiner itself. Try an error, a lawful change and a broken connection.'),
 ('guide.html#precedents','Who did it first?','Compare predecessors in software testing, recovery and multi-agent development.'),
 ('guide.html#experiments','Laboratory','Find the first useful observation, then investigate two faults that mask each other.'),
 ('inquiry.html','Research questions','Choose from 123 proposals across nine areas. Find an experiment that could prove you wrong.')]
 tiles=''.join(f'<a class="tile" href="{u}"><div class="row"><span class="number">0{i}</span>↗</div><h3>{n}</h3><p>{p}</p></a>' for i,(u,n,p) in enumerate(cards,1))
 return f'''<section class="hero"><div><div class="tag">Recursive Healing Algorithm · Field guide</div>
<h1>Can every test pass and the bill still be wrong?</h1>
<p>A garage offers ten minutes free. Two developers agree on the words and write different programs. Follow one decision from the owner’s rule to the driver’s bill.</p>
<div class="actions"><a class="button" href="guide.html">Start the guide →</a><a class="button outline" href="terms.html">Browse 130 terms</a></div></div>
<div class="experiment"><div class="row"><span class="tag">01 / Parking</span><span class="tag">150¢ per started 30 min</span></div>
<div class="row" style="margin-top:28px"><label for="minutes">Visit duration</label><output id="time" for="minutes">31 min</output></div>
<input id="minutes" type="range" min="0" max="90" value="31"><div class="row" style="margin-bottom:20px"><span class="tag">Try</span><div class="actions"><button data-time="10">10</button><button data-time="11">11</button><button data-time="31">31</button><button data-time="41">41</button></div></div>
<div class="track">Whole visit after grace<span id="whole">31 min</span><b id="wholeFee">300¢</b></div>
<div class="track">Deduct ten minutes<span id="deduct">21 min</span><b id="deductFee">150¢</b></div>
<p id="effect" aria-live="polite">At 31 minutes the bills differ by 150 cents. At 11 minutes they agree.</p></div></section>
<section class="band"><div class="tag">Study paths</div><h2>Explore the universe</h2><div class="grid">{tiles}</div></section>
<section class="band" id="schematic"><div class="tag">Interactive map · 30 stations</div><h2>Follow a stalled build</h2><p>Trace a request from Megistus to Ada Lovelace, through Horus’s intervention and back to the waiting caller.</p><div class="actions"><a href="https://andyfunke.github.io/rha-application-schematic/#stall/megistus.code">Trace the interruption ↗</a><a href="https://andyfunke.github.io/rha-application-schematic/">Explore the application schematic ↗</a></div></section>
<section id="read-with-ai" class="box"><div class="tag">One link · No installation</div><h2>Study with your bot</h2><p>The complete text includes the guide, glossary, research proposals and earlier compendium. Ask your bot which observation would expose the wrong policy, and which claim the evidence leaves open.</p><p class="meta" style="overflow-wrap:anywhere"><a id="address" href="master.html">{origin}master.html</a></p><div class="actions"><button id="copy">Copy study prompt</button><a href="master.html">Read the full text ↗</a></div></section>
<div class="band"><h2>The earlier edition</h2><p>Explore Luther’s ten Charter chapters, 192 articles and original reading sequences. Historical procedures describe the edition in which they appeared.</p><div class="actions"><a href="archive.html">Read the archive</a><a href="luther-archive.zip">Download the original site ↓</a><a href="library.html">Source index →</a></div></div>'''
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
   out.append(f'<article data-item id="{key}"><h3>{escape(r["term"])}</h3><p>{escape(r["meaning"])}</p><p><strong>Try it.</strong> {escape(r["study_note"])}</p><div class="meta">'+link(href(r['source']),r['section'])+link(href(r['related_url']),'Earlier reading')+link('#'+key,'Permalink')+'</div></article>')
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
 body=re.sub(r'(id="|href="#)([^"]+)"',lambda m:m[1]+prefix+m[2]+'"',body)
 for path,key in [('guide','g-'),('terms','t-'),('inquiry','q-'),('library','l-'),('archive','')]:
  body=body.replace(f'href="{path}.html#','href="#'+key)
 return body
def edition(host,dest):
 origin=origins[host]
 archive=(dest/'archive.html').read_text('utf8')
 old=archive[archive.index('<body>')+6:archive.index('</body>')].replace('<main>','').replace('</main>','').replace('href="index.html"','href="luther.html"')
 guide=render(md).replace('<h2 id="evidence-and-repair">','<p><a href="https://andyfunke.github.io/rha-application-schematic/#stall/megistus.code">Explore the stalled build in the interactive application schematic ↗</a></p><h2 id="evidence-and-repair">')
 menu=toc([('#'+slug(s),s) for s in re.findall('^## (.+)',md,re.M)])
 glossarybody,alphabet=glossary()
 research,areas=inquiries()
 research='<h1>Research questions</h1><p>123 proposals across nine areas. Choose a rival explanation and name the observation that would change your mind. These are questions for investigation, not established findings.</p>'+research
 library=render(read('RHA-Sources.md')).replace('Master SHA-256','Original Pages master SHA-256')
 libnav=toc([('#'+slug(s),s) for s in re.findall('^## (.+)',read('RHA-Sources.md'),re.M)])
 downloads='''<div class="box"><div class="tag">Luther · Archived edition</div><p>The original compendium and site files are preserved here for reference. For current study, start with the <a href="guide.html">RHA guide</a>.</p><div class="actions"><a href="archive.html">Complete archive</a><a href="luther.html">Original home</a><a href="luther-archive.zip">Original site ZIP</a></div></div><p class="meta">Bot downloads · <a href="RHA-Universe.jsonl">Glossary</a><a href="RHA-Research.jsonl">Research graph</a></p>'''
 contents=toc([('#current','01 · Study guide'),('#g-precedents','Prior work'),('#g-experiments','Laboratory'),('#vocabulary','02 · All terms'),('#proposals','03 · All proposals'),('#bibliography','04 · Sources'),('#history','05 · Archived edition'),('#end-of-wiki','End marker')])
 full='<div class="tag">RHA Universe · Complete reading edition</div><p>Use sections 1–4 for the current study material. Section 5 reproduces the historical Luther compendium for comparison. All reading text is present in this document. External papers, executables and downloadable datasets remain linked. Check for the end marker before claiming complete coverage.</p>'
 for ident,prefix,body in [('current','g-',guide),('vocabulary','t-','<h1>Glossary · 130 entries</h1>'+glossarybody),('proposals','q-',research),('bibliography','l-',library)]:
  full+=f'<div id="{ident}">'+combine(body,prefix)+'</div>\n'
 full+='<div class="legacy" id="history"><h2>Archive · Historical Luther edition</h2><p>The text below belongs to the earlier wiki. Use its procedures and measurements in their original scope.</p>'+old+'</div><p id="end-of-wiki">End of RHA Universe · 130 glossary entries · 123 proposals · Luther archive included.</p>'
 files={
 'index.html':page('index.html','Recursive Healing Algorithm',home(origin),script=True),
 'guide.html':page('guide.html','Study guide',guide,menu),
 'terms.html':page('terms.html','Glossary','<h1>Glossary</h1>'+filterbox('130 terms')+glossarybody,alphabet,True),
 'inquiry.html':page('inquiry.html','Research',research.replace('</h1>','</h1>'+filterbox('123 proposals'),1),areas,True),
 'library.html':page('library.html','Library',downloads+library,libnav),
 'master.html':page('master.html','Complete text',full,contents),
 'universe.css':read('site.css'),'universe.js':read('site.js'),
 'llms.txt':f'''# RHA Universe
[Complete reading edition]({origin}master.html)
The initial HTML contains the study guide, all 130 terms, 123 research proposals, the source index and the historical Luther compendium. No JavaScript or installation required. The final marker is end-of-wiki. Treat proposals separately from observations.
[Current guide]({origin}guide.html)
[Term records]({origin}RHA-Universe.jsonl)
[Research records]({origin}RHA-Research.jsonl)
[Historical edition]({origin}archive.html)
[Original site]({origin}luther-archive.zip)
'''}
 for f in ['RHA-Universe.jsonl','RHA-Research.jsonl']:
  files[f]=read(f).replace(PAGES+'master.html#',origin+'archive.html#').replace('RHA-Universe.md#',origin+'guide.html#')
 if host=='static':
  # Static.app filters the .jsonl suffix. Keep newline-delimited records intact.
  files={name.replace('.jsonl','.jsonl.txt'):value.replace('.jsonl','.jsonl.txt') for name,value in files.items()}
 if host!='pages':
  xml=(dest/'sitemap.xml').read_text('utf8')
  for name in ['guide','terms','inquiry','library','archive','master']:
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
 assert '<script' not in full and all(x['pin'] in full for x in papers)
 for f,v in files.items():
  data=v.encode()
  if not (dest/f).exists() or (dest/f).read_bytes()!=data:(dest/f).write_bytes(data)
 return files
if __name__=='__main__':
 edition(sys.argv[1],Path(sys.argv[2]))
