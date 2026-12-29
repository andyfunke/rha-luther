const get=id=>document.getElementById(id)
const example=get('calculation')
if(example){
 const x=get('x'),out=get('answer'),kind=example.dataset.kind
 function calculate(){
 let n=Number(x.value)
 if(!x.value||!x.checkValidity()){out.textContent='Enter an integer from '+x.min+' to '+x.max+'.';return}
 if(kind==='wire')out.textContent='Physical sheets: '+Math.ceil(n/2)+'. Charge by sheet: '+7*Math.ceil(n/2)+' cents. Charge by page: '+7*n+' cents.'
 if(kind==='parking')out.textContent='Approved fee: '+Math.min(2000,150*Math.ceil(n/30))+' cents. Modified fee: '+Math.min(2000,151*Math.ceil(n/30))+' cents.'
 if(kind==='stock'){
 const [a,b,s]=pairs[n-1],px=i=>10*Math.ceil((24-i)/4)
 out.textContent='Initial shipments of '+a+' and '+b+' units leave '+(24-a)+' and '+(24-b)+' units. Both displays show '+px(a)+' pixels. After shipping '+s+' more from each, the displays show '+px(a+s)+' and '+px(b+s)+' pixels.'
 }
 if(kind==='fit'){
 const row=fit[n]
 out.textContent='Constraints (pages, sheets): '+(row.requirements.map(p=>'('+p.join(', ')+')').join(', ')||'none')+'. Surviving groups: '+(row.groups.map(g=>g.join(' and ')).join(', ')||'none')+'.'
 }
 }
 x.oninput=calculate;calculate()
}
if(get('omit'))get('omit').onchange=()=>{
 const subset=entries.filter(([id])=>!get('omit').checked||!id.startsWith('use-'))
 const graph=new Map(subset.map(([id,,,links])=>[id,links.filter(j=>!get('omit').checked||!j.startsWith('use-'))]))
 const broken=[...graph.values()].flat().filter(j=>!graph.has(j))
 get('count').textContent=graph.size+' entries. '+broken.length+' unresolved links. '+(entries.length-graph.size)+' required entries absent.'
}
if(location.pathname.endsWith('/')||location.pathname.endsWith('index.html')){
 const [type,k,i]=location.hash.slice(1).split('/')
 const id=type==='home'?({fit:'mechanicalgen',wire:'wiring',repair:'parking',stock:'dispatch-board',knot:'quipu'})[k]:type==='topic'?k:type==='rail'?i:null
 if(entries.some(v=>v[0]===id))location.replace('article-'+id+'.html')
 else if(['agent','rails','cases'].includes(type))location.replace(type+'.html')
}
