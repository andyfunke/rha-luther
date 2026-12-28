"""Navigation, article pages and search data for the public wiki."""
from html import escape
from pathlib import Path
import json,re
ROOT=Path(__file__).resolve().parents[1]
def slug(x):return re.sub('[^a-z0-9]+','-',x.lower()).strip('-')
def url(r):return 'entry-'+slug(r['term'].split(' / ')[0])+'.html'
def a(path,text):return f'<a href="{escape(path,quote=True)}">{escape(text)}</a>'
def bullets(items,cls=''):return '<ul class="'+cls+'">'+''.join('<li>'+s+'</li>' for s in items)+'</ul>'
nav={
 'Navigation':[('index.html','Main page'),('alphabetical.html','Alphabetical index'),('glossary.html','Glossary'),('rails.html','Reading sequences'),('research.html','Research')],
 'Tests':[('mudlark.html','Mudlark trial'),('mudlark-atlas.html','Atlas receipts'),('evidence/jacquard/Jacquard.html','Jacquard experiments')],
 'Compendium':[('article-rha-techno-charter.html','Technological Charter')],
 'Reference':[('cases.html','Use cases'),('sources.html','Sources'),('agent.html','Agent access'),('master.html','Full text for bots'),('https://andyfunke.github.io/rha-application-schematic/','Application schematic'),('https://github.com/andyfunke/constellation','Constellation source')]}
nav['Compendium'] += [('index.html#'+key,title) for key,title in re.findall('<h2 id="(section-[0-9]+)">(.*?)</h2>',(ROOT/'luther.html').read_text('utf8'))]
def page(file,name,body,side='',script=False):
 sidebar=''.join('<h2>'+n+'</h2>'+''.join(a(u,l) for u,l in items) for n,items in nav.items()).replace('href="'+file+'"','aria-current="page" href="'+file+'"')
 master=file=='master.html'
 scripts='' if master else '<script defer src="search.js"></script><script defer src="catalog.js"></script><script defer src="universe.js"></script>'
 search='<a href="alphabetical.html">Alphabetical index</a>' if master else '<form id="lookup" role="search" action="alphabetical.html"><input type="search" aria-label="Search the RHA wiki" placeholder="Search the RHA wiki" autocomplete="off" id="keyword"><button>Search</button><div id="matches" aria-live="polite"></div></form>'
 if side:
  if file=='alphabetical.html':body='<div class="alphabet">'+side+'</div>'+body
  else:
   text='<nav class="contents" aria-label="Contents"><b>Contents</b><ol>'+''.join('<li>'+x+'</li>' for x in re.findall('<a .*?</a>',side))+'</ol></nav>'
   body=body.replace('</h1>','</h1>'+text,1) if not master else text+body
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(name)} – RHA Wiki</title>
<link rel="stylesheet" href="universe.css">{scripts}</head><body id="start"><a href="#main" class="skip">Skip to article</a>
<header class="mast"><div class="bar"><a class="brand" href="index.html">RHA <b>Wiki</b></a><div class="searchbar">{search}<a href="master.html">Full text for bots</a></div><nav class="mobile"><a href="index.html">Main page</a><a href="alphabetical.html">A–Z</a><a href="research.html">Research</a><a href="master.html">Full text</a><a href="sources.html">Sources</a></nav></div></header>
<div class="layout"><aside>{sidebar}</aside><main id="main"><div class="copy">{body}</div>
<footer class="site"><a href="index.html">Main page</a><a href="sources.html">Source index</a><a href="rails.html">Reading sequences</a><a href="#start">Back to top</a></footer></main></div></body></html>
'''
