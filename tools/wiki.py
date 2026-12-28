"""Navigation, article pages and search data for the public wiki."""
from html import escape
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
def slug(x):return re.sub('[^a-z0-9]+','-',x.lower()).strip('-')
def url(r):return 'entry-'+slug(r['term'].split(' / ')[0])+'.html'
def a(path,text):return f'<a href="{escape(path,quote=True)}">{escape(text)}</a>'
def bullets(items,cls=''):return '<ul class="'+cls+'">'+''.join('<li>'+s+'</li>' for s in items)+'</ul>'
groups={'RHA and Constellation':'RHA and Constellation','Foundations':'Principles','From an idea to an obligation':'Jacquard cases','Turning disagreement into a test':'Testing and generation','Who does what':'Patrons and operations','Evidence and repair':'Execution, evidence and repair','Six judgments':'Six judgments','Wider research vocabulary':'Related projects and research'}
nav={'Navigation':[('index.html','Main page'),('terms.html','All articles (A–Z)'),('guide.html','Study guide'),('inquiry.html','Research questions'),('library.html','Sources and archives')],
 'Tests':[('mudlark.html','Mudlark trial'),('mudlark-atlas.html','Atlas receipts')],
 'Topics':[('index.html#'+slug(k),v) for k,v in groups.items()],
 'Reference':[('guide.html#precedents','Related work'),('guide.html#experiments','Experiments'),('https://andyfunke.github.io/rha-application-schematic/','Application schematic'),('master.html','Full text for bots'),('archive.html','Luther archive'),('https://github.com/andyfunke/constellation','Constellation source')]}
def page(file,name,body,side='',script=False):
 sidebar=''.join('<h2>'+n+'</h2>'+''.join(a(u,l) for u,l in items) for n,items in nav.items()).replace('href="'+file+'"','aria-current="page" href="'+file+'"')
 master=file=='master.html'
 scripts='' if master else '<script defer src="catalog.js"></script><script defer src="universe.js"></script>'
 search='<a href="terms.html">Alphabetical index</a>' if master else '<form id="lookup" role="search" action="terms.html"><input type="search" aria-label="Search the RHA wiki" placeholder="Search the RHA wiki" autocomplete="off" id="keyword"><button>Search</button><div id="matches" aria-live="polite"></div></form>'
 if side:
  if file=='terms.html':body='<div class="alphabet">'+side+'</div>'+body
  else:
   text='<nav class="contents" aria-label="Contents"><b>Contents</b><ol>'+''.join('<li>'+x+'</li>' for x in re.findall('<a .*?</a>',side))+'</ol></nav>'
   body=body.replace('</h1>','</h1>'+text,1) if not master else text+body
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(name)} – RHA Wiki</title>
<link rel="stylesheet" href="universe.css">{scripts}</head><body id="start"><a href="#main" class="skip">Skip to article</a>
<header class="mast"><div class="bar"><a class="brand" href="index.html">RHA <b>Wiki</b></a><div class="searchbar">{search}<a href="master.html">Full text for bots</a></div><nav class="mobile"><a href="index.html">Main page</a><a href="terms.html">A–Z</a><a href="inquiry.html">Research</a><a href="master.html">Full text</a><a href="library.html">Sources</a></nav></div></header>
<div class="layout"><aside>{sidebar}</aside><main id="main"><div class="copy">{body}</div>
<footer class="site"><a href="index.html">Main page</a><a href="library.html">Source index</a><a href="archive.html">Luther archive</a><a href="#start">Back to top</a></footer></main></div></body></html>
'''
def home(terms):
 text="""<h1>Recursive Healing Algorithm</h1>
<p>The <b>Recursive Healing Algorithm</b> (<a href="entry-rha.html">RHA</a>) is a family of procedures for checking work against a requirement, locating the cause of a failure and examining the result again after a correction. The procedure is recursive because the check itself, or any part of the work it examines, may require its own investigation.</p>
<p><a href="entry-constellation.html">Constellation</a> applies RHA to software engineering. Its named procedures, called <a href="entry-patron.html">Patrons</a>, divide responsibility for developing specifications, generating tests, constructing software and checking what reaches the recipient.</p>
<p>For an illustrated case, see the <a href="guide.html#parking">parking fee example</a>. For comparisons with existing methods, see <a href="guide.html#precedents">prior work</a>.</p>
<h2>Tests and case studies</h2><p><a href="mudlark.html">Mudlark</a> examines how a signed priority passed through specification, construction, a failed examination and two repairs. <a href="mudlark-atlas.html">Atlas receipts</a> · <a href="mudlark-atlas.csv">Exchange CSV</a> · <a href="mudlark-workshop.html">Workshop</a> · <a href="mudlark-genesis.html">Genesis</a></p>
<h2>Articles by subject</h2><p class="meta"><a href="terms.html">Alphabetical index</a> · <a href="guide.html">Study guide</a> · <a href="inquiry.html">Research questions</a> · <a href="master.html">Complete wiki in one document</a></p>"""
 for k,label in groups.items():
  entries=sorted([r for r in terms if r['section']==k],key=lambda r:r['term'].lower())
  assert entries,k
  text+='<h3 id="'+slug(k)+'">'+label+'</h3>'+bullets([a(url(r),r['term']) for r in entries],'catalog')
 return text+'''<h2 id="read-with-ai">Reference material</h2>
<p>The <a href="master.html">single-page edition</a> includes the guide, definitions, proposals and historical articles in the initial HTML response. The <a href="library.html">source index</a> lists references and machine-readable data.</p>
<p id="schematic">See also the <a href="https://andyfunke.github.io/rha-application-schematic/">application schematic</a> and the <a href="archive.html">original Luther compendium</a>.</p>'''
def articles(terms,papers):
 topics={p.stem:json.loads(p.read_text('utf8'))['topic'] for p in (ROOT/'agent/topics').glob('*.json')}
 bypin={p['pin']:p for p in papers}
 def key(r):return r['related_url'].split('#')[-1].removeprefix('article-')
 bykey={}
 for r in terms:bykey.setdefault(key(r),[]).append(r)
 names={alias.lower():r for r in terms for alias in r['term'].split(' / ') if len(alias)>2}
 pattern=re.compile(r'(?<![\w-])(?:'+'|'.join(re.escape(n) for n in sorted(names,key=len,reverse=True))+r')(?![\w-])',re.I)
 def load_rows(paths,n):
  rows={}
  for path in paths:
   for line in path.read_text('utf8').splitlines():
    key,*fields=line.split('|')
    assert key not in rows and len(fields)==n and all(fields),(key,path)
    rows[key]=fields
  return rows
 directory=ROOT/'tools/edition'
 essays=load_rows(directory.glob('article-*.psv'),5)
 contrasts=load_rows([directory/'comparisons.psv'],1)
 assert set(contrasts)==set(essays)
 sources=load_rows([directory/'precedents.psv'],3)
 assert set(essays)=={url(r)[6:-5] for r in terms}
 results={}
 catalog=[]
 for r in terms:
  k=key(r);t=topics.get(k,{})
  cat=r['section'];title=r['term'];path=url(r)
  related=[]
  def mention(m):
   other=names[m[0].lower()]
   if other==r or other in related:return m[0]
   related.append(other)
   return a(url(other),m[0])
  def prose(x):return '<p>'+pattern.sub(mention,escape(x))+'</p>'
  body='<div class="crumb">'+a('index.html','Main page')+' › '+a('index.html#'+slug(cat),groups[cat])+'</div><h1>'+escape(title)+'</h1>'
  lead=r['meaning']
  subject=title.split(' / ')[0]
  lead={
   'Host':'A host is the environment that provides tools, storage and intelligence for assigned operations.',
   'Workshop':'Workshop develops an unsettled premise with the owner before construction.',
   'SpecGen':'SpecGen governs specification steps and routes finite comparisons.',
   'Daedalus':'Daedalus works backward from a required effect to identify a missing condition or design change.',
   'Janus':'Janus challenges a choice with a material rival and an observation that can distinguish the two.',
   'Triple Hecate':'Triple Hecate expands obligations and examines what must survive reduction. In construction TestGen it writes case sentences for features and ROOT.',
   'Archimedes':'Archimedes mechanically compares finite predictions or tracks coverage by witnesses.',
   'Trismegistus':'Trismegistus translates work between levels of detail and challenges the result at designated crossings.',
   'Jacquard':'Jacquard organizes rules, dependencies and observable cases into rows.',
   'Genesis':'Genesis is the construction host for approved new local Python applications.',
   'Legis':'Legis compiles authorized work and its dependencies into an execution order.',
   'Horus':'Horus supervises dispatch, collects evidence and settles the assembled work.',
   'Ada Lovelace':'Ada Lovelace examines intermediate state and checks returns against outstanding obligations.',
   'TestGen':'TestGen turns approved case sentences into executable checks, including whole-product checks.',
   'CodeGen':'CodeGen builds a candidate feature from its admitted scope and tests.',
   'Oracle Compiler':'The Oracle Compiler derives expected observations from supplied rules.',
   'Wiring':'Wiring connects producers and consumers when both are ready.',
   'Parallax':'Parallax compares the same obligation on both sides of a crossing. In TestGen it checks that admitted tests correspond to retained sentences.',
   'Ariadne':'Ariadne investigates surviving failures and assigns responsibility from available evidence.',
   'Chiron ledgers':'Chiron ledgers record events and measurements.',
   'Supergit':'Supergit relates revisions, identities, dependencies and replay evidence.',
  }.get(subject,lead)
  ident=path[6:-5]
  ref,heading,importance,method,study=essays[ident]
  label,uri,comparison=sources[ref]
  scope='RHA principle' if cat=='Foundations' else 'RHA procedure'
  if cat=='Wider research vocabulary' or ident in ('corruptibility','bloom','artifactgen','mechanicalgen'):
   scope='Related project or research direction'
  if cat=='Six judgments':scope='RHA examination criterion'
  if ident in ('rha','constellation','recursive-test-battery'):scope='Project overview'
  body+='<p class="meta">'+scope+'</p>'
  lead={
   'superlativity':'Superlativity is the RHA principle of judging a proposed change relative to an existing position, a direction of improvement and properties that must survive.',
   'coherence':'Coherence asks whether all the applicable duties can hold together in a single realization.',
   'convergence':'Convergence is the RHA judgment that the required effect has reached the specified recipient under the agreed conditions.',
   'rha':'The Recursive Healing Algorithm (RHA) is a family of procedures for identifying a discrepancy, investigating its cause and returning a correction to the level where the original obligation was made.',
   'constellation':'Constellation is the software engineering package that coordinates RHA procedures for specification, construction, examination and repair.',
   'canary':'Canary is an RHA research method for testing an examiner with controlled defects and permissible changes.',
   'reaper':'Reaper is a proposed RHA diagnostic method for explaining groups of failures, including faults that mask each other.',
   'quipu':'Quipu is an RHA convention for pointing to one canonical subject while retaining the identity of each use.',
   'negative-construction':'Negative construction is the design procedure Daedalus uses to infer a missing requirement from an obstruction.',
   'positive-janus':'Positive Janus generates plausible alternatives with different consequences for a decision.',
   'negative-janus':'Negative Janus searches for a case that satisfies the premises of a claim while contradicting its conclusion.',
   'wright-brothers':'Wright Brothers is the Constellation procedure for deferring one blocked caller while independent work continues.',
   'flash-healing':'Flash Healing assigns a correction to the branch responsible for a demonstrated fault and reopens the affected downstream examinations.',
   'patron':'A Patron is a named RHA procedure with a subject, inputs, permitted actions and an expected return.',
  }.get(ident,lead)
  body+=prose(lead)
  body+='<h2>'+escape(heading)+'</h2>'+prose(importance)
  body+='<h2>How it works</h2>'+prose(method)
  body+='<h2>Prior art</h2><p>'+a(uri,label)+'</p>'+prose(comparison)+prose(contrasts[ident][0])
  body+='<h2>Proposed investigation</h2>'+prose(study)
  body+='<p class="meta">'+a(r['source'].replace('RHA-Universe.md','guide.html'),'Study guide — '+cat)+'</p>'
  qs=[bypin[x] for x in t.get('research',{}).get('papers',[]) if x in bypin]
  if not t:
   qs=[p for p in papers if 'research--'+p['slug']==k]

  if qs:body+='<h2>Related research questions</h2>'+bullets([a('inquiry.html#'+p['slug'],p['question']) for p in qs])
  for v in t.get('related',[])+t.get('referenced_by',[]):
   for other in bykey.get(v,[]):
    if other!=r and other not in related:related.append(other)
  if not related:related.extend(q for q in terms if q!=r and q['section']==cat and q not in related)
  if ident in ('atlas','genesis','workshop','ada-lovelace','flash-healing','false-battery','g3-discrimination','chiron-ledgers'):
   body+='<h2>Recorded trial</h2><p>'+a('mudlark.html','Mudlark · signed priority and independent examination')+' · '+a('mudlark-atlas.html','Atlas receipts')+'</p>'
  body+='<h2>See also</h2>'+bullets([a(url(q),q['term']) for q in related[:9]],'catalog')
  base='https://github.com/andyfunke/constellation/blob/'+r['edition']+'/'
  references=[a('archive.html#'+r['related_url'].split('#')[1],r['related_reading']+' — Luther archive'),a(uri,label)]
  if scope!='Related project or research direction' and ident!='recursive-test-battery':
   references.append(a(base+'README.md#constellation-map','Constellation module register and pinned sources'))
  if ident in ('workshop','specgen','daedalus','janus','archimedes','triple-hecate','positive-janus','negative-janus'):
   references.append(a(base+'skills/chiron-constellation/references/workshop.md','Workshop procedure'))
  if ident in ('horus','legis','ada-lovelace','testgen','codegen','trismegistus','born-red','parallax','chiron-ledgers'):
   references.append(a(base+'skills/horus/references/legis.md','Legis dispatch contract'))
  if ident in ('wright-brothers','ariadne','flash-healing','false-battery'):
   references.append(a(base+'skills/chiron-constellation/references/rail-execution.md','Execution and recovery procedure'))
  if ident=='genesis':references.append(a(base+'recovery/Genesis.md','Genesis construction host'))
  if ident=='flash-healing':references.append(a(base+'recovery/README.md','Parking trials c05 and c06'))
  if ident=='recursive-test-battery':references.append(a('https://github.com/andyfunke/recursive-test-battery','Test battery and trial records'))
  if 'minute' in method or 'parking' in importance.lower():references.append(a(base+'tests/rows/parking.md','Parking rules and test rows'))
  body+='<h2>References</h2>'+bullets(references)
  results[path]=page(path,title,body)
  catalog.append([title,path,'Article',r['meaning']])
 assert len(results)==len(terms)
 catalog.extend([p['title'],'inquiry.html#'+p['slug'],'Research',p['question']] for p in papers)
 catalog.extend([['Mudlark trial','mudlark.html','Test','planting scheduler priority examiner repair'],['Mudlark Atlas receipts','mudlark-atlas.html','Evidence','exchange register tickets CSV'],['Mudlark Workshop receipts','mudlark-workshop.html','Evidence','specification Ada'],['Mudlark Genesis receipts','mudlark-genesis.html','Evidence','construction Flash Healing']])
 results['catalog.js']='const catalog='+json.dumps(catalog,ensure_ascii=False)+';\n'
 return results
