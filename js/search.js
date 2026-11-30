/* Seitensuche: Index aus js/search-index.json (erzeugt mit _suche.py), lädt erst beim ersten Öffnen */
(()=>{
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const norm=t=>String(t).toLowerCase().replace(/ä/g,'a').replace(/ö/g,'o').replace(/ü/g,'u').replace(/ß/g,'s');
const btn=document.getElementById('sbtn');if(!btn)return;
let box,inp,list,idx=null,sel=-1,last=null;
const VORSCHLAEGE=['Rückenschmerzen','Termin','Kursplan','Massage','Rezept','Parkplätze'];
function build(){
box=document.createElement('div');box.className='sbox';box.hidden=true;
box.innerHTML='<div class="spanel" role="dialog" aria-modal="true" aria-label="Suche"><form class="sform" role="search"><input id="sinp" type="search" placeholder="Wobei können wir helfen? z. B. Rücken, Kursplan, Parken" autocomplete="off" enterkeyhint="search" aria-label="Suchbegriff"><button type="button" class="sclose" aria-label="Suche schließen">✕</button></form><div class="slist" id="slist" aria-live="polite"></div><p class="shint">Pfeiltasten und Enter zum Auswählen · Esc schließt</p></div>';
document.body.appendChild(box);
inp=box.querySelector('#sinp');list=box.querySelector('#slist');
box.addEventListener('click',e=>{if(e.target===box||e.target.closest('.sclose'))close()});
box.querySelector('form').addEventListener('submit',e=>{e.preventDefault();const a=list.querySelector('a.on')||list.querySelector('a.r');if(a)location.href=a.getAttribute('href')});
inp.addEventListener('input',()=>render(inp.value));
list.addEventListener('click',e=>{const b=e.target.closest('[data-q]');if(b){inp.value=b.dataset.q;render(b.dataset.q);inp.focus()}});
box.addEventListener('keydown',e=>{
if(e.key==='Escape'){close();return}
if(e.key==='Tab'){const f=[...box.querySelectorAll('input,button,a')];const i=f.indexOf(document.activeElement);if(e.shiftKey&&i<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&i===f.length-1){e.preventDefault();f[0].focus()}}
if(e.key==='ArrowDown'||e.key==='ArrowUp'){const a=[...list.querySelectorAll('a.r')];if(!a.length)return;e.preventDefault();sel=(sel+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a.forEach((x,i)=>x.classList.toggle('on',i===sel));a[sel].scrollIntoView({block:'nearest'})}})}
function open(){
if(!box)build();last=document.activeElement;
const m=document.getElementById('menu'),b=document.getElementById('burger');
if(m&&m.classList.contains('open')&&b)b.click();
box.hidden=false;document.documentElement.style.overflow='hidden';btn.setAttribute('aria-expanded','true');inp.focus();
if(!idx)fetch('js/search-index.json').then(r=>r.json()).then(d=>{idx=d.map(e=>({...e,nh:norm(e.h),nt:norm(e.t)}));render(inp.value)}).catch(()=>{list.innerHTML='<p class="snone">Die Suche konnte nicht geladen werden. Bitte das Menü nutzen.</p>'});
render(inp.value)}
function close(){if(!box||box.hidden)return;box.hidden=true;document.documentElement.style.overflow='';btn.setAttribute('aria-expanded','false');(last&&last.focus?last:btn).focus()}
function mark(txt,terms){const n=norm(txt);if(n.length!==txt.length)return esc(txt);
const hits=[];terms.forEach(w=>{let i=n.indexOf(w);while(i>=0){hits.push([i,i+w.length]);i=n.indexOf(w,i+w.length)}});
if(!hits.length)return esc(txt);hits.sort((a,b)=>a[0]-b[0]);const m=[];hits.forEach(x=>{const l=m[m.length-1];if(l&&x[0]<=l[1])l[1]=Math.max(l[1],x[1]);else m.push(x)});
let r='',c=0;m.forEach(([a,b])=>{r+=esc(txt.slice(c,a))+'<mark>'+esc(txt.slice(a,b))+'</mark>';c=b});return r+esc(txt.slice(c))}
function snippet(e,terms){
let p=-1;for(const w of terms){const i=e.nt.indexOf(w);if(i>=0){p=i;break}}
const s=p<0?0:Math.max(0,p-50);let out=e.t.slice(s,s+150);if(s>0)out='… '+out;if(s+150<e.t.length)out+=' …';
return mark(out,terms)}
function render(q){
sel=-1;const terms=norm(q).replace(/ae|oe|ue/g,m=>m[0]).split(/\s+/).filter(w=>w.length>1);
if(!terms.length){list.innerHTML='<p class="shead">Häufig gesucht</p><div class="schips">'+VORSCHLAEGE.map(v=>'<button type="button" data-q="'+esc(v)+'">'+esc(v)+'</button>').join('')+'</div>';return}
if(!idx){list.innerHTML='<p class="snone">Suche wird geladen …</p>';return}
const res=idx.map(e=>{let sc=0;for(const w of terms){const h=e.nh.includes(w),t=e.nt.includes(w);if(!h&&!t){sc=-1;break}sc+=(h?5:0)+(t?1:0)}return {e,sc}}).filter(x=>x.sc>0).sort((a,b)=>b.sc-a.sc).slice(0,8);
if(!res.length){list.innerHTML='<p class="snone">Nichts gefunden für „'+esc(q)+'“. Versuchen Sie ein anderes Wort, oder rufen Sie uns an: <a href="tel:+497181253232">07181 253232</a>.</p>';return}
list.innerHTML=res.map(({e})=>'<a class="r" href="'+esc(e.u)+'"><span class="sw">'+esc(e.s)+'</span><strong>'+mark(e.h,terms)+'</strong><span class="ss">'+snippet(e,terms)+'</span></a>').join('')}
btn.addEventListener('click',open);
document.addEventListener('keydown',e=>{if((e.key==='/'&&!/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName))||(e.key==='k'&&(e.ctrlKey||e.metaKey))){e.preventDefault();open()}});
})();
/* Treffer aus „Behandlungen“: passende Aufklapp-Box öffnen (physiotherapie.html?b=Name) */
(()=>{const b=new URLSearchParams(location.search).get('b');if(!b)return;
let n=0;const t=setInterval(()=>{const d=[...document.querySelectorAll('.acc-list details')].find(x=>x.querySelector('summary')&&x.querySelector('summary').firstChild.textContent.trim()===b);
if(d){clearInterval(t);if(d.hidden||getComputedStyle(d).display==='none'){const all=document.querySelector('#filters button');if(all)all.click()}
d.open=true;d.scrollIntoView({block:'center'})}else if(++n>40)clearInterval(t)},150)})();
