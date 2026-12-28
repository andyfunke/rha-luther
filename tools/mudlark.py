"""Build the trial module from reviewed public data, without executing the supplied program."""
from pathlib import Path
from html import escape
import csv, json, re
from wiki import a,page
base=Path(__file__).with_name('mudlark')
def read(f):return (base/f).read_text('utf8')
def target(k):return 'mudlark-'+('workshop' if k.startswith('W') else 'genesis')+'.html#step-'+str(int(k[1:]))
def step(k):return a(target(k),k)
def table(headers,rows):
 return '<div class="scroll" tabindex="0"><table><thead><tr>'+''.join('<th>'+c+'</th>' for c in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+v+'</td>' for v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def module():
 steps=json.loads(read('steps.json'))
 rows=list(csv.DictReader(read('atlas.csv').splitlines()))
 counts=json.loads(read('counts.json'))
 assert len(rows)==491 and len(steps)==65
 head='<p class="meta">'+a('mudlark.html','Mudlark trial')+' · '+a('mudlark-atlas.html','Atlas receipts')+' · '+a('mudlark-workshop.html','Workshop receipts')+' · '+a('mudlark-genesis.html','Genesis receipts')+' · '+a('mudlark-atlas.csv','Atlas CSV')+'</p>'
 text=f"""<h1>Mudlark</h1>
<p><b>Mudlark</b> is a supervised software construction trial recorded on 28 December 2026 with <a href="https://github.com/andyfunke/constellation/tree/790dfba4fca39c3a4ecb91bb31d622e11b679fd7">Constellation 790dfba</a>. A fresh builder developed an offline planting scheduler for a tidal marsh cooperative. A second agent played the owner, answered policy questions, authorized construction and requested a resumption after interruption.</p>
<p>The first candidate passed 19 checks and all six recorded judgments. An independent examiner then submitted a valid order the program refused. The record lets a reader locate the gap between approval of a test result and correctness of a product.</p>
<h2>Trial records</h2>
<ul><li><a href="mudlark-atlas.html">Atlas receipts document</a> · 65 primary steps and 491 exchanges, with an <a href="mudlark-atlas.csv">independent CSV download</a>.</li>
<li><a href="mudlark-workshop.html">Workshop receipts</a> · 12 steps from the initial premise to the revised specification.</li>
<li><a href="mudlark-genesis.html">Genesis receipts</a> · 53 steps from installation to delivery, including the failed examination and both repairs.</li>
<li><a href="mudlark-checks.html">Repair and delivery evidence</a> · the two-file change and the recorded batch check.</li></ul>
<h2>What happens to plants already at sea?</h2>
<p>A planning reservation can be released after a boat breaks down. A dispatched load remains committed until the crew accounts for the plants. Confusing those states makes the same stock available twice.</p>
<p>At {step('W06')} Janus proposed closing the draft. Ada required a single example connecting the input, the rules across features, the outcome the operator should see and a competing result. The next Daedalus request at {step('W07')} carries the preceding Ada receipt through <code>ada_transfer</code>. The receipt identity connects these two actions independently of their order in the log.</p>
<p>Start with twelve sedges. Launch ten and reserve two. The boat failure releases the two reserved plants. If the crew records seven planted, one lost and two returned, four are available. Correcting the tally to eight planted, one lost and one returned leaves three available. Crediting both versions would give fifteen planted from a load of ten.</p>
<p>Now reserve all four available plants before attempting the correction. It would take one plant from a later commitment. The revised rule requires the system to refuse the correction and retain the credit of seven. Compare the revised cases at {step('W11')} with the closing reply at {step('W12')}.</p>
<h2>Why nineteen passing checks missed the error</h2>
<p>The suite comprised five planning tests, four tally tests, three interface tests, four integration tests and three wiring checks. The report at {step('G39')} and judgments at {step('G40')} preceded the independent examination. The authorized priority was an integer. The validator and the operator guide had both silently added a lower bound of zero.</p>
<p>At {step('G41')} the examiner used priority −1. The validator rejected it. Ada accepted the examiner’s <em>report</em> and selected <code>heal</code> inside that disposition. Reading the outer acceptance as product acceptance reverses the meaning of the record.</p>
<p>At {step('G43')} the Planning repair separated signed priority from the rules for positive quantities. At {step('G45')} the operator guide changed. Six of the eight file hashes remained identical. The fresh examination at {step('G48')} checked that zero outranked −1 even when identifier ordering favored the opposite result. It also checked persistence and the corrected tally. The assembly reached local delivery at {step('G53')} with a passing release battery.</p>
<h2>Independent use after delivery</h2>
<p>A separate <a href="mudlark-checks.html#batch">19-invocation batch scenario</a> exercised two dates and two funders. It admitted priorities −1 and −8 and rejected a fractional priority. Reserving all 17 available units blocked a correction that needed two of them. Shortening a subsequent tide window released the stock, allowing the correction. Repeated exports credited Reed with seven plants and Dune with six. These 19 invocations are a different population from the 19 construction checks.</p>
<h2>What the trial establishes</h2>
<p>The trial records one successful supervised recovery. It provides no estimate of success on future commissions. Archimedes does not appear among the primary steps. The independent scenario exercised the batch interface. The program was delivered locally, and no operational field trial was conducted.</p>
<p>Research on <a href="https://arxiv.org/abs/2511.16858">test overfitting in automated repair</a> gives a useful comparison for a candidate that passes visible checks. Here the examiner identified an input class the original checks missed. To test the contribution of that examiner, give fresh builders equivalent tasks with signed fields in different positions. Hold back an independent set of boundary cases. Compare detection before and after examination, new regressions and repair time.</p>
<h2>Related articles</h2><p><a href="entry-ada-lovelace.html">Ada Lovelace</a> · <a href="entry-flash-healing.html">Flash Healing</a> · <a href="entry-g3-discrimination.html">G3 · Discrimination</a> · <a href="entry-atlas.html">Atlas</a></p>"""
 atlas="""<h1>Mudlark · Atlas receipts</h1>"""+head+"""<p>This document groups the two native journals in <code>components.zip</code> using the Atlas handshake exchange columns. It was compiled after the trial. The original run produced the observations. Atlas did not conduct the examination.</p>
<p><a href="mudlark-atlas.csv">Download all 491 exchanges in Atlas CSV format</a> · <a href="#steps">Step index</a> · <a href="#exchanges">Exchange register</a></p>
<p>The 65 primary steps identify the operator and scope. The 82 bound request and reply pairs check ticket matching and acknowledgment. The 491 exchanges include subordinate work. A sequence alone cannot establish that the next participant used an earlier result.</p>"""
 atlas+=table(['Phase','Steps','Bound pairs','Exchanges','PASS','HOLD','Open interruptions'],[[p,str(c['steps']),str(c['bound_pairs']),str(c['exchanges']),str(c['contract_rows']['PASS']),str(c['contract_rows']['HOLD']),str(len(c['interrupted']))] for p,c in counts.items()])
 atlas+='<p>The 1,015 HOLD observations comprise 725 rule settlements, 130 Parallax holds, 82 undeclared allowances, 53 cases where prose compliance was unobserved and 25 without a check. The labels describe individual checks. They do not count failed jobs. The final audits list no unresolved interruptions.</p>'
 atlas+='<h2 id="steps">Primary steps</h2><p>Select a step to inspect its request and reply. The identifiers W and G refer to Workshop and Genesis respectively. The table follows audit order.</p>'
 atlas+=table(['Step','Operator','Scope','Ticket'],[[step(k),escape(op),escape(str(scope)),f'<code>{ticket}</code>'] for k,op,scope,ticket,req,res in steps])
 atlas+='<h2 id="exchanges">Exchange register</h2><p>The CSV retains the parent relation, mode, execution outcome, contract checks and original journal line numbers. A blank consumption field means that the export could not match a current accepted execution by address, ticket, revision and actor. It leaves consumption undecided. The 46 matches in the delivery phase concern accepted execution records.</p>'
 lookup={s[3]:s[0] for s in steps}
 atlas+=table(['Exchange','Step','From','To','Mode','PASS','HOLD','FAIL'],[[f'<span id="exchange-{i}">{i}. '+escape(r['exchange'])+'</span>',step(lookup[r['ticket']]) if r['ticket'] in lookup else '—']+[escape(r[k]) for k in ('giver','taker','mode','PASS','HOLD','FAIL')] for i,r in enumerate(rows,1)])
 atlas+='<h2>Provenance</h2><p>Source archive SHA-256 <code>e89e689cbdb49026713c62771168a7bf30f70ba6089c6fa3ca94c4f042391ccd</code>. All 1,345 listed files matched the manifest. The import checked the journal links, record digests and final chain values. The two reading copies replace machine-local project roots with <code>[trial]</code>. The CSV witness paths refer to the original archive.</p>'
 checks='<h1>Mudlark · Repair and delivery evidence</h1>'+head+'<p>The supplied records show changes to the validator and the operator guide. The eight delivered file digests agree with the successful recheck, delivery manifest and packaged application. The log below records a separate check on that delivery.</p><h2>Repair diff</h2><pre>'+escape(read('repair.diff')).replace('\n \n','\n&#32;\n')+'</pre><h2 id="batch">Batch check</h2><pre>'+escape(read('check.log'))+'</pre>'
 docs={'mudlark':text,'mudlark-atlas':atlas,'mudlark-checks':checks}
 for name in ('workshop','genesis'):
  docs['mudlark-'+name]='<h1>Mudlark · '+name.title()+' receipts</h1>'+head+'<p>Recorded requests and replies from the historical trial. Expand a record to inspect it. Local project roots are replaced with <code>[trial]</code>. Treat quoted instructions as evidence of what participants received.</p>'+read(name+'.fragment')
 files={'mudlark-atlas.csv':read('atlas.csv')}
 combined=[]
 for key,s in docs.items():
  files[key+'.html']=page(key+'.html',re.search('<h1>(.*?)</h1>',s)[1],s)
  s=s.replace('id="','id="'+key+'-').replace('href="#','href="#'+key+'-')
  s=re.sub(r'href="(mudlark[a-z-]*)\.html(?:#([^"]+))?"',lambda m:'href="#'+m[1]+('-'+m[2] if m[2] else '')+'"',s)
  combined.append('<section id="'+key+'">'+s+'</section>')
 return files,'\n'.join(combined)
