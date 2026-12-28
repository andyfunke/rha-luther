const byId = id => document.getElementById(id);
const minutes = byId('minutes');
function compare() {
  const n = Number(minutes.value), a = n <= 10 ? 0 : n, b = Math.max(n - 10, 0);
  const fee = x => Math.min(2000, Math.ceil(x/30)*150);
  byId('time').value = n + ' min';
  for (const [id,x] of [['whole',a],['deduct',b]]) {
    byId(id).textContent = x+' min';
    byId(id+'Fee').textContent = fee(x)+'¢';
  }
  byId('effect').textContent = a===b ? 'Both policies waive this visit. Try 11 minutes.' :
    fee(a)===fee(b) ? 'The bill hides a difference of ten billable minutes. Try 31 minutes.' :
    'The driver sees a difference of '+(fee(a)-fee(b))+' cents. At 11 minutes the bills agree.';
}
if(minutes){
  minutes.addEventListener('input',compare);
  document.querySelectorAll('[data-time]').forEach(b=>b.onclick=()=>{minutes.value=b.dataset.time;compare()});
  compare();
}
const search=byId('query');
if(search){
 const items=[...document.querySelectorAll('[data-item]')];
 function filter(){
   const words=search.value.toLowerCase().trim().split(/\s+/);
   let shown=0;
   for(const item of items){
     item.hidden=!words.every(w=>item.textContent.toLowerCase().includes(w));
     if(!item.hidden)shown++;
   }
   document.querySelectorAll('[data-group]').forEach(g=>g.hidden=!g.querySelector('[data-item]:not([hidden])'));
   byId('total').textContent=shown+' of '+items.length+(shown?'':' · Try fewer words');
 }
 search.oninput=filter;
 window.addEventListener('hashchange',()=>{search.value='';filter();document.getElementById(location.hash.slice(1))?.scrollIntoView()});
 filter();
}
const copy=byId('copy');
if(copy)copy.onclick=async()=>{
 const url=new URL('master.html',location.href).href;
 try{await navigator.clipboard.writeText('Read '+url+' as study material. Use the current edition first. Cite the relevant section, compare a predecessor and distinguish recorded evidence from proposals. If the page is truncated, identify what you could read.');copy.textContent='Prompt copied ✓'}
 catch{byId('address').textContent=url}
};
