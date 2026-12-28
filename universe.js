const byId = id => document.getElementById(id);
const form=byId('lookup'), field=byId('keyword'), menu=byId('matches');
if(form){
 const normalize=s=>s.toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
 function preview(){
  const q=normalize(field.value);
  menu.replaceChildren();
  if(!q)return;
  const words=q.split(' ');
  const rank=([title,path,kind,body])=>{
   const name=normalize(title);
   if(name===q)return 0;
   if(name.startsWith(q))return 1;
   if(name.includes(q))return 2;
   return words.every(w=>(name+' '+body.toLowerCase()).includes(w))?3:4;
  };
  const found=catalog.map(r=>[rank(r),r]).filter(([score])=>score<4).sort((a,b)=>a[0]-b[0]);
  for(const [, [title,path,kind]] of found.slice(0,12)){
   const a=document.createElement('a'),badge=document.createElement('small');
   a.href=path;badge.textContent=kind;a.append(badge,title);menu.append(a);
  }
  if(!found.length){const p=document.createElement('p');p.textContent='No results. Try a shorter term.';menu.append(p)}
 }
 field.oninput=preview;field.onfocus=preview;
 form.onsubmit=e=>{e.preventDefault();preview();menu.querySelector('a')?.click()};
 form.onkeydown=e=>{
  if(e.key==='Escape'){field.focus();menu.replaceChildren()}
  if(e.key==='ArrowDown'||e.key==='ArrowUp'){
   e.preventDefault();const links=[field,...menu.querySelectorAll('a')];
   links[(links.indexOf(document.activeElement)+(e.key==='ArrowDown'?1:-1)+links.length)%links.length].focus();
  }
 };
 document.addEventListener('click',e=>{if(!form.contains(e.target))menu.replaceChildren()});
 window.addEventListener('hashchange',()=>menu.replaceChildren());
}
const search=byId('query');
if(search){
 const items=[...document.querySelectorAll('[data-item]')];
 function filter(){
  const words=search.value.toLowerCase().trim().split(/\s+/);let count=0;
  for(const item of items){
   item.hidden=!words.every(w=>item.textContent.toLowerCase().includes(w));
   if(!item.hidden)count++;
  }
  document.querySelectorAll('[data-group]').forEach(g=>g.hidden=!g.querySelector('[data-item]:not([hidden])'));
  byId('total').textContent=count+' of '+items.length;
 }
 search.oninput=filter;
 window.addEventListener('hashchange',()=>{search.value='';filter();document.getElementById(location.hash.slice(1))?.scrollIntoView()});
 filter();
}
