{
const $=s=>document.querySelector(s);
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* Tabellen: Spaltenbeschriftung für die Mobil-Ansicht */
document.querySelectorAll('.stack td').forEach(c=>{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''});

/* Menü */
const b=$('#burger'),m=$('#menu');
if(b&&m){b.addEventListener('click',()=>{const o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰';document.documentElement.style.overflow=o?'hidden':'';document.documentElement.classList.toggle('menu-open',o)})}

/* Google-Bewertung im Hero: zeigt sich nur, wenn echte Werte vorliegen.
   Fester Wert (Stand asOf) aus dem Google-Profil. Ist endpoint gesetzt, holt die Seite aktuelle Werte
   von einem Worker (Places API) und nutzt bei Fehlern weiter den festen Wert. */
const REVIEWS={rating:4.4,count:74,asOf:'2026-11-29',endpoint:'https://reviews-physio-aktiv.ehmann-hannes07.workers.dev'};
const rt=$('#rating');
const showRating=(rating,count)=>{if(!rt||!rating||!count)return;const r=Math.max(0,Math.min(5,Number(rating))),n=String(r).replace('.',',');
rt.innerHTML=`<span class="stars" style="--r:${r/5*100}%" aria-hidden="true">★★★★★</span><span><b>${n}</b> von 5 · ${count} Bewertungen bei Google</span>`;
rt.setAttribute('aria-label',`Google-Bewertung ${n} von 5 Sternen bei ${count} Bewertungen`);rt.hidden=false};
showRating(REVIEWS.rating,REVIEWS.count);
const vs=$('#voices'),vl=$('#vlist'),strip=$('.reviews');
const showVoices=list=>{if(!vs||!vl||!Array.isArray(list))return;const items=list.filter(v=>v&&v.text).slice(0,3);if(!items.length)return;
vl.innerHTML=items.map(v=>{const r=Math.max(0,Math.min(5,Number(v.rating)||0));
return `<div class="vitem"><blockquote>${esc(v.text)}</blockquote><div class="vmeta"><b>${v.url?`<a href="${esc(v.url)}" target="_blank" rel="noopener">${esc(v.author||'Google-Nutzer')}</a>`:esc(v.author||'Google-Nutzer')}</b>${r?`<span class="stars" style="--r:${r/5*100}%" aria-hidden="true">★★★★★</span> <span class="sr">${r} von 5 Sternen</span><br>`:''}${esc(v.when||'')} bei Google</div></div>`}).join('');
vs.hidden=false;if(strip)strip.hidden=true};
if(rt&&REVIEWS.endpoint){fetch(REVIEWS.endpoint).then(r=>r.ok?r.json():Promise.reject()).then(d=>{if(d&&d.rating&&d.count)showRating(d.rating,d.count);if(d)showVoices(d.reviews)}).catch(()=>{})}

/* Öffnungszeiten */
const H=[["Montag",[7,20]],["Dienstag",[8,21]],["Mittwoch",[7,20]],["Donnerstag",[8,21]],["Freitag",[7,18],"nur Fitness"],["Samstag",[9,13]],["Sonntag",[9,13]]];
const pad=n=>String(n).padStart(2,'0');
const now=new Date(),di=(now.getDay()+6)%7;
document.querySelectorAll('.hoursBody').forEach(tb=>{tb.innerHTML=H.map((h,i)=>`<tr class="${i===di?'today':''}"><td>${h[0]}${h[2]?' ('+h[2]+')':''}</td><td>${pad(h[1][0])}:00 – ${h[1][1]}:00 Uhr</td></tr>`).join('')});
const st=$('#statusText');
if(st){const hr=now.getHours()+now.getMinutes()/60,td=H[di],open=hr>=td[1][0]&&hr<td[1][1];
st.textContent=open?`Heute geöffnet bis ${td[1][1]}:00 Uhr${td[2]?' ('+td[2]+')':''}`:(hr<td[1][0]?`Heute ab ${pad(td[1][0])}:00 Uhr geöffnet`:`Morgen ab ${pad(H[(di+1)%7][1][0])}:00 Uhr wieder für Sie da`);
if(!open)$('#dot').classList.add('off')}

/* Behandlungen filtern */
const fl=$('#filters');
if(fl){const items=[...document.querySelectorAll('[data-cat]')];const cats=['Alle',...new Set(items.map(i=>i.dataset.cat))];let cur='Alle';
const r=()=>{fl.innerHTML=cats.map(c=>`<button class="chip" type="button" aria-pressed="${c===cur}" data-c="${esc(c)}">${esc(c)}</button>`).join('');items.forEach(i=>i.hidden=!(cur==='Alle'||i.dataset.cat===cur))};
fl.addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(c){cur=c.dataset.c;r()}});r()}

/* Team-Karussell */
const reel=$('#reel');
if(reel){const step=d=>{const f=reel.querySelector('figure');reel.scrollBy({left:d*(f.offsetWidth+14),behavior:'smooth'})};
$('#prev').addEventListener('click',()=>step(-1));$('#next').addEventListener('click',()=>step(1));
reel.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();step(1)}if(e.key==='ArrowLeft'){e.preventDefault();step(-1)}})}

/* Team-Filter */
const tg=$('#teamGroups');
if(tg){const items=[...document.querySelectorAll('.names [data-g]')];const gs=['Alle',...new Set(items.flatMap(i=>i.dataset.g.split(',')))];let cur='Alle';
const r=()=>{tg.innerHTML=gs.map(c=>`<button class="chip" type="button" aria-pressed="${c===cur}" data-c="${esc(c)}">${esc(c)}</button>`).join('');items.forEach(i=>i.hidden=!(cur==='Alle'||i.dataset.g.split(',').includes(cur)))};
tg.addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(c){cur=c.dataset.c;r()}});r()}

/* Formular */
const f=$('#termin');
if(f){const q=new URLSearchParams(location.search).get('thema');const sel=$('#fArt');if(q&&sel){[...sel.options].forEach(o=>{if(o.text===q)o.selected=true})}
f.addEventListener('submit',e=>{e.preventDefault();let ok=true;[$('#fName'),$('#fTel')].forEach(x=>{const bad=!x.value.trim();x.style.borderColor=bad?'#ff9b8a':'';if(bad)ok=false});if(ok){$('#ok').style.display='block';f.querySelector('button').disabled=true}})}
}
