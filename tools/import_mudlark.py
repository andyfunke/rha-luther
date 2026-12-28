"""Validate the supplied trial and extract only its public reading material. No trial code runs."""
from pathlib import Path
import csv, hashlib, json, io, re, sys
from zipfile import ZipFile
from collections import defaultdict,Counter

out=Path(__file__).with_name('mudlark')
out.mkdir(exist_ok=True)
z=ZipFile(sys.argv[1])
sha=lambda b:hashlib.sha256(b).hexdigest()
digest=sha(Path(sys.argv[1]).read_bytes())
assert digest=='e89e689cbdb49026713c62771168a7bf30f70ba6089c6fa3ca94c4f042391ccd'
def read(name):return z.read(name).decode('utf8').replace('\r','')
def data(name):return json.loads(z.read(name))
def write(name,s):
 assert not re.search(r'(?i)andre|/mnt/|/users/|onedrive|[a-z]:\\|/home/|api[_-]?key|password|<script|oninput=|private key|[\w.]+@[\w.]+\.\w+',s),name
 (out/name).write_bytes(s.encode())
manifest=data('SHA256.json')
assert len(manifest)==1345 and len(z.namelist())==1346
assert all(sha(z.read(k))==v for k,v in manifest.items())
counts=data('counts.json')
steps=[json.loads(l) for l in z.read('steps.jsonl').splitlines() if l]
byid={r['id']:r for r in steps}
assert len(steps)==len(byid)==65
transfer=byid['W07']['request']['inputs']['ada_transfer']['sha256']
assert data('runs/workshop/refs/'+transfer)['receipt']['sha256']==byid['W06']['record']['ada']
assert byid['G41']['ada_disposition']['value']['move']=='heal'
assert len(byid['G41']['reply']['unsatisfied'])==2
assert byid['G48']['reply']['value']['verdict']=='PASS'
delivered=data('runs/Marsh/delivery.json')
files=delivered['files']
old=byid['G41']['reply']['value']['candidate']
assert len(files)==8 and files==byid['G48']['reply']['value']['candidate']==byid['G53']['reply']['value']['files']
assert {k for k in files if files[k]!=old[k]}=={'Planning/planning.py','Mudlark/README.md'}
app=ZipFile(io.BytesIO(z.read('runs/Mudlark.zip')))
assert all(sha(app.read(k))==sha(z.read('runs/Marsh/delivery/'+k))==v for k,v in files.items())
assert any(r['run']==delivered['battery'] and r['verdict']=='PASS' for r in data('runs/Marsh/run.json')['false_battery'].values())
assert 'green 19' in read('runs/Marsh/report/report.md')
assert read('delivery-check.log').count(' exit ')==19
rows=[]
index=[]
for phase,folder in [('Workshop','workshop'),('Genesis','Marsh')]:
 source=read(phase+'.html')
 body=source[source.index('<article'):source.index('</html>')]
 for tag in re.findall('<[^>]*>',body):
  assert re.fullmatch(r'</?(?:p|b|br|details|pre|h2|small|summary)>|<article id="step-\d+" class="(?:turn)?">|</article>',tag),tag
 body=body.replace(r'C:\\Users\\andre\\OneDrive\\Documents\\ChatGPT\\RHA Harness\\Mudlark','[trial]').replace('/mnt/c/Users/andre/OneDrive/Documents/ChatGPT/RHA Harness/Mudlark','[trial]')
 write(phase.lower()+'.fragment',body)
 audit=data(phase+'-audit.json')
 phase_steps=[s for s in steps if s['phase']==phase]
 assert [r['record'] for r in phase_steps]==audit['exchanges']
 assert len(phase_steps)==counts[phase]['steps']==body.count('<article')
 for i,s in enumerate(phase_steps,1):
  r=s['record']
  assert s['id']==phase[0]+str(i).zfill(2) and r['ticket'] in body
  index.append([s['id'],r['operator'],s['request']['scope'],r['ticket'],r['request'],r['reply']])
 path='runs/'+folder+'/receipts/records.jsonl'
 accepted=data('runs/'+folder+'/run.json')['accepted']
 log=z.read(path).splitlines()
 grouped=defaultdict(list)
 prev=None
 for line_no,line in enumerate(log,1):
  obj=json.loads(line)
  v=obj['record']
  assert obj['key']==sha(json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode())
  assert obj['prev']==prev
  prev=sha(line)
  grouped[v['exchange']].append((line_no,v))
 assert prev==audit['last_line_sha256']==counts[phase]['last_line_sha256']
 assert len(grouped)==counts[phase]['exchanges']
 assert Counter(v['verdict'] for g in grouped.values() for _,v in g)==counts[phase]['contract_rows']
 for eid,events in grouped.items():
  start,r=events[0]
  end=events[-1][0]
  assert end-start+1==len(events)
  o=r['occurrence']
  ran=next((v['ran'] for _,v in events if 'ran' in v),{})
  acc=accepted.get(o['address'],{})
  joined=bool(not r['parent'] and o['phase']=='execute' and o['ticket'] and o['revision'] and
    acc.get('ticket')==o['ticket'] and acc.get('revision')==o['revision'] and acc.get('actor','').endswith('/'+str(o['operator'])))
  row=dict(folder=folder,exchange=eid,parent=r['parent'],giver=r['giver'],taker=r['taker'],**o,
    patron=ran.get('patron'),mode=ran.get('mode'),ran=ran.get('ran'),outcome=ran.get('outcome'),
    consumed=acc.get('consumed') if joined else None,current=acc.get('current') if joined else None,
    returned_port=acc.get('output') if joined else None,**{k:sum(v['verdict']==k for _,v in events) for k in ['PASS','HOLD','FAIL']},
    checks=json.dumps([[v['name'],v['verdict'],v['basis']] for _,v in events],ensure_ascii=False,separators=(',',':')),
    witness=f'{path}#L{start}-L{end}')
  rows.append(row)
 print(phase,len(grouped),len(log),len(accepted))
assert len(rows)==491
assert not any(str(v).startswith(('=','+','-','@')) for row in rows for v in row.values() if v)
stream=io.StringIO()
w=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
w.writeheader()
w.writerows(rows)
write('atlas.csv',stream.getvalue())
write('steps.json',json.dumps(index,ensure_ascii=False,indent=1)+'\n')
write('check.log',read('delivery-check.log'))
write('repair.diff',read('repair.diff'))
write('counts.json',json.dumps(counts,indent=2)+'\n')
print('Matched current returns:',Counter((r['folder'],r['consumed']) for r in rows))
