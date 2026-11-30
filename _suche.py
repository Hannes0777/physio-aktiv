# Erzeugt js/search-index.json aus den HTML-Seiten. Nach inhaltlichen Änderungen erneut ausführen: python _suche.py
import re, json, glob
from html.parser import HTMLParser
SKIP={'script','style','header','nav','footer','noscript','svg','button','select','option'}
LABEL={'index':'Start','physiotherapie':'Physiotherapie','rueckentraining':'Rückentraining','fitness':'Fitness','kurse':'Kurse & Reha','ernaehrung':'Ernährung','team':'Team','karriere':'Karriere','kontakt':'Kontakt'}
class P(HTMLParser):
    def __init__(s):
        super().__init__(convert_charrefs=True); s.skip=0; s.entries=[]; s.cur=None; s.id=''; s.inh=None; s.h=''
    def new(s,head):
        s.cur={'h':head,'id':s.id,'t':[]}; s.entries.append(s.cur)
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in SKIP: s.skip+=1
        if s.skip: return
        if a.get('id') and not t in('input','textarea'): s.id=a['id']
        if t in('h1','h2','h3'): s.inh=t; s.h=''
        if t in('br','p','li','div','tr'): s.cur and s.cur['t'].append(' ')
    def handle_endtag(s,t):
        if t in SKIP and s.skip: s.skip-=1; return
        if s.skip: return
        if t==s.inh:
            s.new(re.sub(r'\s+',' ',s.h).strip()); s.inh=None
    def handle_data(s,d):
        if s.skip: return
        if s.inh: s.h+=d; return
        if s.cur is None: s.new('')
        s.cur['t'].append(d)
out=[]
for f in sorted(glob.glob('*.html')):
    n=f[:-5]
    if n not in LABEL: continue
    src=open(f,encoding='utf-8').read()
    title=re.search(r'<title>(.*?)</title>',src,re.S).group(1)
    p=P(); p.feed(src)
    main=''
    for e in p.entries:
        txt=re.sub(r'\s+',' ',''.join(e['t'])).strip()
        if not e['h'] and len(txt)<20: continue
        if len(txt)<15 and not e['h']: continue
        out.append({'s':LABEL[n],'u':f+('#'+e['id'] if e['id'] else ''),'h':e['h'] or LABEL[n],'t':txt[:700]})
# Per JS aus content/*.json eingesetzte Inhalte ergänzen
b=json.load(open('content/behandlungen.json',encoding='utf-8'))
for x in b['behandlungen']:
    liste=' '.join((l.get('titel','')+' '+l.get('text','')) for l in x.get('liste',[]))
    hilft=('Hilft bei: '+x['hilft_bei']) if x.get('hilft_bei') else ''
    t=' '.join([x.get('untertitel',''),x.get('text',''),liste,hilft])
    out.append({'s':'Behandlung','u':'physiotherapie.html?b='+x['name'].replace(' ','%20'),'h':x['name'],'t':re.sub(r'\s+',' ',t)[:700]})
tm=json.load(open('content/team.json',encoding='utf-8'))
for x in tm['personen']:
    out.append({'s':'Team','u':'team.html','h':x['name'],'t':x.get('rolle','')})
json.dump(out,open('js/search-index.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(out),'Einträge')
