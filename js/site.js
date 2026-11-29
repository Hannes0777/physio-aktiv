{
const $=s=>document.querySelector(s);
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const getJSON=u=>fetch(u,{cache:'no-cache'}).then(r=>r.ok?r.json():null).catch(()=>null);


/* Aktion im Startbild (kleiner Hinweis unten links): Inhalt aus content/aktion.json (im CMS pflegbar). Ohne Datei bleibt der HTML-Text stehen. */
const deal=$('#dealMain');
if(deal){fetch('content/aktion.json',{cache:'no-cache'}).then(r=>r.ok?r.json():Promise.reject()).then(d=>{
if(!d)return;if(d.aktiv===false){deal.hidden=true;return}
if(d.link&&/^(?:[a-z0-9_\-]+\.html(?:#[\w\-]*)?|#[\w\-]+|https?:\/\/[^\s"']+)$/i.test(d.link))deal.setAttribute('href',d.link);
const set=(id,v)=>{const el=document.getElementById(id);if(el&&v)el.textContent=v};
set('dealTag',d.label);set('dealTitle',d.titel)}).catch(()=>{})}


/* Seitentexte (Überschriften, Einleitung) aus content/seiten.json */
{const page=(location.pathname.split('/').pop()||'index.html').replace('.html','')||'index';
const key={index:'startseite'}[page]||page;
getJSON('content/seiten.json').then(d=>{const p=d&&d[key];if(!p)return;
const setT=(el,v)=>{if(el&&v)el.textContent=v};
if(key==='startseite'){const h=$('.hero h1');
if(h&&p.titel){h.innerHTML=esc(p.titel).replace(/\*([^*]+)\*/g,'<em>$1</em>')}
setT($('.hero .kick'),p.kick);setT($('.hero .lg'),p.text);setT($('.hero .sm'),p.text_kurz)}
else if(key==='kontakt'){setT($('.contact h1'),p.titel)}
else{setT($('.phead h1'),p.titel);setT($('.phead .kick'),p.kick);setT($('.phead p'),p.text)}})}

/* Kontaktdaten: ersetzen Adresse, Telefon, E-Mail überall auf der Seite (content/kontakt.json) */
getJSON('content/kontakt.json').then(d=>{if(!d)return;
const OLD={telefon:'07181 253232',email:'info@p-aktiv.de',strasse:'Arnoldstr. 5',plz_ort:'73614 Schorndorf'};
const rep=[];['telefon','email','strasse','plz_ort'].forEach(k=>{if(d[k]&&String(d[k]).trim()&&d[k]!==OLD[k])rep.push([OLD[k],String(d[k]).trim()])});
if(rep.length){const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);const nodes=[];while(w.nextNode()){const n=w.currentNode;if(n.parentElement&&!/^(SCRIPT|STYLE|TEXTAREA)$/.test(n.parentElement.tagName))nodes.push(n)}
nodes.forEach(n=>{let t=n.nodeValue;rep.forEach(([a,b])=>{t=t.split(a).join(b)});if(t!==n.nodeValue)n.nodeValue=t})}
if(d.telefon&&d.telefon!==OLD.telefon){const digits=String(d.telefon).replace(/[^\d+]/g,'').replace(/^0/,'+49');document.querySelectorAll('a[href^="tel:+497181253232"]').forEach(a=>a.setAttribute('href','tel:'+digits))}
if(d.email&&d.email!==OLD.email&&/^[^\s@"'<>]+@[^\s@"'<>]+$/.test(d.email))document.querySelectorAll('a[href^="mailto:info@p-aktiv.de"]').forEach(a=>a.setAttribute('href','mailto:'+d.email));
const pk=$('#parkenText');if(pk&&d.parken)pk.textContent=d.parken});

/* Karriere aus dem CMS */
{const vl=$('#vorteileList');
if(vl)getJSON('content/karriere.json').then(d=>{if(!d)return;
if(d.intro){const i=d.intro,set=(id,v)=>{const el=document.getElementById(id);if(el&&v)el.textContent=v};set('kIntroKick',i.kick);set('kIntroTitle',i.titel);set('kIntroLead',i.lead);set('kIntroText',i.text)}
if(Array.isArray(d.vorteile)&&d.vorteile.length)vl.innerHTML=d.vorteile.map(v=>`<div class="card"><span class="k">${esc(v.kategorie||'')}</span><h3>${esc(v.titel||'')}</h3><p>${esc(v.text||'')}</p></div>`).join('')})}

/* Fitness aus dem CMS: Angebote, Ziele, Trainingsplan-Schritte */
{const ol=$('#offerList');
if(ol)getJSON('content/fitness.json').then(d=>{if(!d)return;
if(Array.isArray(d.angebote)){const items=d.angebote.filter(a=>a&&a.titel);
if(items.length){ol.innerHTML=items.map(a=>`<div class="offer"><div><span class="k">${esc(a.label||'')}</span><h3>${esc(a.titel)}</h3>${a.text?`<p>${esc(a.text)}</p>`:''}</div>${a.preis?`<b class="offerprice">${esc(a.preis)}</b>`:''}</div>`).join('');$('#angebote').hidden=false}}
const zl=$('#zieleList');if(zl&&Array.isArray(d.ziele)&&d.ziele.length)zl.innerHTML=d.ziele.map(z=>`<li>${esc(z)}</li>`).join('');
const sl=$('#schritteList');if(sl&&Array.isArray(d.schritte)&&d.schritte.length)sl.innerHTML=d.schritte.map((s,i)=>`<li><span class="n">${i+1}</span><div><h3>${esc(s.titel||'')}</h3><p>${esc(s.text||'')}</p></div></li>`).join('')})}

/* Menü */
const b=$('#burger'),m=$('#menu');
if(b&&m){b.addEventListener('click',()=>{const o=m.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'✕':'☰';document.documentElement.style.overflow=o?'hidden':'';document.documentElement.classList.toggle('menu-open',o)})}

/* Google-Bewertung im Hero: zeigt sich nur, wenn echte Werte vorliegen.
   Fester Wert (Stand asOf) aus dem Google-Profil. Ist endpoint gesetzt, holt die Seite aktuelle Werte
   von einem Worker (Places API) und nutzt bei Fehlern weiter den festen Wert. */
const REVIEWS={rating:4.4,count:74,asOf:'2026-11-29',endpoint:'https://reviews-physio-aktiv.ehmann-hannes07.workers.dev'};
const rt=$('#rating');
const showRating=(rating,count)=>{if(!rt||!rating||!count)return;const r=Math.max(0,Math.min(5,Number(rating))),n=String(r).replace('.',',');
rt.innerHTML=`<span class="stars" style="--r:${r/5*100}%" aria-hidden="true">★★★★★</span><span><b>${n}</b><span class="rl"> von 5</span> · ${count} Bewertungen<span class="rl"> bei Google</span></span>`;
const vm=$('#vsum');if(vm)vm.innerHTML=`<span class="vbig">${n}</span><span><span class="stars" style="--r:${r/5*100}%" aria-hidden="true">★★★★★</span><br>${count} Bewertungen bei Google</span>`;
rt.setAttribute('aria-label',`Google-Bewertung ${n} von 5 Sternen bei ${count} Bewertungen`);rt.hidden=false};
showRating(REVIEWS.rating,REVIEWS.count);
const vs=$('#voices'),vt=$('#vtrack'),strip=$('.reviews');
const initials=n=>(String(n||'G').replace(/[^\p{L}\s.]/gu,'').split(/[\s.]+/).filter(Boolean).slice(0,2).map(w=>w[0].toUpperCase()).join('')||'G');
const voiceCard=(v,hid)=>{const r=Math.max(0,Math.min(5,Number(v.rating)||0)),nm=esc(v.author||'Google-Nutzer');
return `<article class="vcard"${hid?' aria-hidden="true"':''}><header><span class="vav" aria-hidden="true">${esc(initials(v.author))}</span><div><b>${v.url?`<a href="${esc(v.url)}" target="_blank" rel="noopener"${hid?' tabindex="-1"':''}>${nm}</a>`:nm}</b><span class="vwhen">${r?`<span class="stars" style="--r:${r/5*100}%" aria-hidden="true">★★★★★</span> <span class="sr">${r} von 5 Sternen, </span>`:''}${esc(v.when||'')}</span></div></header><blockquote>${esc(v.text)}</blockquote></article>`};
const showVoices=list=>{if(!vs||!vt||!Array.isArray(list))return;const items=list.filter(v=>v&&v.text).slice(0,5);if(!items.length)return;
vt.innerHTML=items.map(v=>voiceCard(v,false)).join('')+items.map(v=>voiceCard(v,true)).join('');
vt.style.setProperty('--dur',Math.max(40,items.length*16)+'s');vs.hidden=false;if(strip)strip.hidden=true};
if(rt&&REVIEWS.endpoint){fetch(REVIEWS.endpoint).then(r=>r.ok?r.json():Promise.reject()).then(d=>{if(d&&d.rating&&d.count)showRating(d.rating,d.count);if(d)showVoices(d.reviews)}).catch(()=>{})}

/* Einblenden beim Scrollen: einmalig, nur ohne "Bewegung reduzieren" */
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
const sel='.band .kick,.band h2,.band .lead,.tiles .tile,.photo,.collage,.facts,.band .acts,.cards .card,.reel,.person,.crew h2,table,.cta,.promos .wrap>div,.vsum';
const els=[...document.querySelectorAll(sel)].filter(e=>!e.closest('.hero,.phead,header,footer,.marq'));
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;io.unobserve(el);requestAnimationFrame(()=>{el.classList.add('in')});
el.addEventListener('transitionend',ev=>{if(ev.propertyName==='transform'){el.classList.remove('rv','in');el.style.removeProperty('--d')}})}),{threshold:.12,rootMargin:'0px 0px -6% 0px'});
els.forEach(el=>{const sib=[...el.parentElement.children].filter(c=>c.matches(sel));el.style.setProperty('--d',Math.min(sib.indexOf(el),5)*90+'ms');el.classList.add('rv');io.observe(el)})}

/* Öffnungszeiten: Standardwerte, werden aus content/oeffnungszeiten.json überschrieben (im CMS pflegbar) */
let H=[["Montag",[7,20],""],["Dienstag",[8,21],""],["Mittwoch",[7,20],""],["Donnerstag",[8,21],""],["Freitag",[7,18],"nur Fitness"],["Samstag",[9,13],""],["Sonntag",[9,13],""]];
const pad=n=>String(n).padStart(2,'0');
const now=new Date(),di=(now.getDay()+6)%7;
const AB={Montag:'Mo',Dienstag:'Di',Mittwoch:'Mi',Donnerstag:'Do',Freitag:'Fr',Samstag:'Sa',Sonntag:'So'};
const isOpenDay=h=>h[1][1]>h[1][0];
const renderHours=()=>{
document.querySelectorAll('.hoursBody').forEach(tb=>{tb.innerHTML=H.map((h,i)=>`<tr class="${i===di?'today':''}"><td>${esc(h[0])}${h[2]?' ('+esc(h[2])+')':''}</td><td>${isOpenDay(h)?`${pad(h[1][0])}:00 – ${h[1][1]}:00 Uhr`:'geschlossen'}</td></tr>`).join('')});
const st=$('#statusText');
if(st){const hr=now.getHours()+now.getMinutes()/60,td=H[di],open=isOpenDay(td)&&hr>=td[1][0]&&hr<td[1][1];
let txt;
if(open)txt=`Heute geöffnet bis ${td[1][1]}:00 Uhr${td[2]?' ('+td[2]+')':''}`;
else if(isOpenDay(td)&&hr<td[1][0])txt=`Heute ab ${pad(td[1][0])}:00 Uhr geöffnet`;
else{let k=1;while(k<7&&!isOpenDay(H[(di+k)%7]))k++;const nx=H[(di+k)%7];txt=k===1?`Morgen ab ${pad(nx[1][0])}:00 Uhr wieder für Sie da`:`${nx[0]} ab ${pad(nx[1][0])}:00 Uhr wieder für Sie da`}
st.textContent=txt;const dot=$('#dot');if(dot)dot.classList.toggle('off',!open)}
const fh=document.querySelector('.foot-hours');
if(fh){const groups=[];H.forEach(h=>{if(!isOpenDay(h))return;const key=h[1][0]+'-'+h[1][1]+'|'+h[2];let g=groups.find(x=>x.key===key);if(!g){g={key,days:[],von:h[1][0],bis:h[1][1],hint:h[2]};groups.push(g)}g.days.push(AB[h[0]]||h[0])});
fh.textContent=groups.map(g=>g.days.join('/')+' '+g.von+'–'+g.bis+(g.hint?' ('+g.hint+')':'')).join(' · ')+' Uhr'}};
renderHours();
getJSON('content/oeffnungszeiten.json').then(d=>{if(d&&Array.isArray(d.tage)&&d.tage.length===7){const nh=d.tage.map(t=>[String(t.tag),[Number(t.von),Number(t.bis)],t.hinweis?String(t.hinweis):""]);if(nh.every(h=>isFinite(h[1][0])&&isFinite(h[1][1]))){H=nh;renderHours()}}});

/* Tabellen: Spaltenbeschriftung für die Mobil-Ansicht (auch für aus dem CMS geladene Zeilen) */
const labelCells=()=>document.querySelectorAll('.stack td').forEach(c=>{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''});
labelCells();

/* Kurse: Präventionskurse und Kursplan aus dem CMS */
{const pk=$('#pkTable tbody'),kp=$('#kpTable tbody');
if(pk)getJSON('content/praeventionskurse.json').then(d=>{if(d&&Array.isArray(d.kurse)&&d.kurse.length){pk.innerHTML=d.kurse.map(k=>`<tr><td><b>${esc(k.name||'')}</b>${k.code?`<br><span class="badge">${esc(k.code)}</span>`:''}</td><td>${esc(k.inhalt||'')}</td><td>${esc(k.umfang||'')}</td><td>${esc(k.leitung||'')}</td><td class="n">${esc(k.preis||'')}</td></tr>`).join('');labelCells()}});
if(kp)getJSON('content/kursplan.json').then(d=>{if(d&&Array.isArray(d.kurse)&&d.kurse.length){kp.innerHTML=d.kurse.map(k=>`<tr><td><b>${esc(k.name||'')}</b></td><td>${esc(k.art||'')}</td><td>${esc(k.tag||'folgt')}</td><td>${esc(k.zeit||'folgt')}</td><td>${esc(k.raum||'folgt')}</td></tr>`).join('');labelCells()}})}

/* Team aus dem CMS */
{const crews=[...document.querySelectorAll('.crew')];
if(crews.length)getJSON('content/team.json').then(d=>{if(!d||!Array.isArray(d.personen)||!d.personen.length)return;
const ini=n=>String(n||'').replace(/[^\p{L}\s.]/gu,'').split(/[\s.\-]+/).filter(Boolean).slice(0,2).map(w=>w[0].toUpperCase()).join('');
const order=['Leitung','Therapie','Training','Rezeption'];
const card=p=>{const nm=esc(p.name||''),ro=esc(p.rolle||''),ph=String(p.foto||'').replace(/^\/+/,'');
return ph&&/^img\/[\w\-\.\/]+$/i.test(ph)?`<figure class="person"><img src="${esc(ph)}" alt="${nm}, ${ro}" width="300" height="400" loading="lazy"><figcaption><b>${nm}</b><span>${ro}</span></figcaption></figure>`
:`<figure class="person none"><em>Foto folgt</em><div class="ini" aria-hidden="true">${esc(ini(p.name))}</div><figcaption><b>${nm}</b><span>${ro}</span></figcaption></figure>`};
const html=order.map(g=>{const ps=d.personen.filter(p=>p.gruppe===g);if(!ps.length)return'';
return `<div class="crew"><h2>${g} <small>${ps.length} ${ps.length===1?'Person':'Personen'}</small></h2><div class="crewgrid${g==='Leitung'?' lead':''}">${ps.map(card).join('')}</div></div>`}).join('');
const parent=crews[0].parentElement;crews.forEach(c=>c.remove());parent.insertAdjacentHTML('beforeend',html)})}


/* Team-Karussell */
const reel=$('#reel');
if(reel){const step=d=>{const f=reel.querySelector('figure');reel.scrollBy({left:d*(f.offsetWidth+14),behavior:'smooth'})};
$('#prev').addEventListener('click',()=>step(-1));$('#next').addEventListener('click',()=>step(1));
reel.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();step(1)}if(e.key==='ArrowLeft'){e.preventDefault();step(-1)}})}

/* Behandlungen: Filter (Desktop) und aufklappbare Kategorien (Handy/Tablet). Wird nach dem Laden aus dem CMS erneut ausgeführt. */
let filterCur='Alle';
const initTreat=()=>{
const list=$('.acc-list');if(!list)return;
const items=[...list.querySelectorAll('details[data-cat]')];
const fl=$('#filters');
if(fl){const cats=['Alle',...new Set(items.map(i=>i.dataset.cat))];if(!cats.includes(filterCur))filterCur='Alle';
const r=()=>{fl.innerHTML=cats.map(c=>`<button class="chip" type="button" aria-pressed="${c===filterCur}" data-c="${esc(c)}">${esc(c)}</button>`).join('');items.forEach(i=>i.hidden=!(filterCur==='Alle'||i.dataset.cat===filterCur))};
if(!fl.dataset.bound){fl.dataset.bound='1';fl.addEventListener('click',e=>{const c=e.target.closest('[data-c]');if(c){filterCur=c.dataset.c;fl.__r()}})}
fl.__r=r;r()}
list.querySelectorAll('.catbtn').forEach(b=>b.remove());
if(matchMedia('(max-width:899px)').matches){const seen=[];
items.forEach(it=>{const c=it.dataset.cat;if(seen.includes(c))return;seen.push(c);
const grp=items.filter(x=>x.dataset.cat===c);
const b=document.createElement('button');b.type='button';b.className='catbtn';b.setAttribute('aria-expanded','false');
b.innerHTML=`<span>${esc(c)}<small>${grp.length} Behandlungen</small></span>`;
grp.forEach(x=>{x.classList.add('gclosed');x.hidden=false});
b.addEventListener('click',()=>{const open=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',open);grp.forEach(x=>x.classList.toggle('gclosed',!open))});
list.insertBefore(b,it)})}};
initTreat();
{const list=$('.acc-list');
if(list)getJSON('content/behandlungen.json').then(d=>{if(!d||!Array.isArray(d.behandlungen)||!d.behandlungen.length)return;
list.innerHTML=d.behandlungen.map(b=>{const paras=String(b.text||'').split(/\n\s*\n/).map(t=>t.trim()).filter(Boolean).map(t=>`<p>${esc(t)}</p>`).join('');
const ul=Array.isArray(b.liste)&&b.liste.length?`<ul>${b.liste.map(l=>`<li><b>${esc(l.titel||'')}:</b> ${esc(l.text||'')}</li>`).join('')}</ul>`:'';
const helps=b.hilft_bei?`<p class="helps"><b>Hilft bei:</b> <strong>${esc(b.hilft_bei)}</strong></p>`:'';
return `<details data-cat="${esc(b.kategorie||'')}"><summary>${esc(b.name||'')}${b.untertitel?`<small>${esc(b.untertitel)}</small>`:''}</summary><div class="body">${paras}${ul}${helps}</div></details>`}).join('');
const h2=document.querySelector('#filters')?.closest('div')?.querySelector('h2');if(h2&&/Behandlungsformen/.test(h2.textContent))h2.textContent=d.behandlungen.length+' Behandlungsformen';
initTreat()})}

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
