# Costruisce fonti/registro-fonti.csv dal registro grezzo, dalle note R01-R12 e dal rapporto.
# Uso: python3 script/registro_contesto.py . ; python3 script/registro_sintesi.py . ; python3 script/registro_costruisci.py .
# Le correzioni a mano stanno in fonti/registro-correzioni.txt.
import csv,re,json,glob,os,sys
import os,sys; os.makedirs(sys.argv[1]+'/script/_tmp',exist_ok=True)
base=sys.argv[1]
rows=list(csv.DictReader(open(base+'/fonti/registro-fonti-grezzo.csv',encoding='utf-8-sig')))
doms=[r['dominio'] for r in rows]
JW=r'(alta|alto|media-alta|medio-alta|media|medio|bassa|basso|medio-bassa|media-bassa|bassa-media|nulla|scartat[ao]|inutile)'
jre=re.compile(r'(utilit[àa]|giudizio|valutazione)[^|\n]{0,25}?\b'+JW+r'\b',re.I)
def domre(d): return re.compile(r'(?<![\w.-])(?:[\w-]+\.)*'+re.escape(d)+r'(?![\w-])',re.I)
files=sorted(glob.glob(base+'/ricerche/R*.md'))+[base+'/rapporti/2026-12-12-aspetti-e-fonti.md']
data={}
texts={}
for f in files:
    L=open(f,encoding='utf-8').read().split('\n')
    tag=os.path.basename(f)[:3] if 'ricerche' in f else 'RAP'
    texts[tag]=L
out={d:[] for d in doms}
res={d:domre(d) for d in doms}
for tag,L in texts.items():
    h2=h3=''
    heads=[]
    for i,l in enumerate(L):
        if l.startswith('## '): h2=l[3:40]; h3=''
        elif l.startswith('###'): h3=l.lstrip('#').strip()[:50]
        heads.append((h2,h3))
    for d in doms:
        rx=res[d]
        for i,l in enumerate(L):
            if not rx.search(l): continue
            # judgment: same line, or following sub-lines
            j=''
            if l.startswith('|'):
                cells=[c.replace('*','').strip() for c in l.strip().strip('|').split('|')]
                m=re.match(JW,cells[-1],re.I) if cells else None
                if m: j=cells[-1][:40]
            if not j:
                m=jre.search(l.replace('*',''))
                if m: j=m.group(0)[-30:]
            if not j and not l.startswith('|'):
                a=i
                while a>0 and L[a-1].strip(): a-=1
                if L[a].startswith('**') or L[a].startswith('- **'):
                    b=i
                    while b<len(L) and L[b].strip(): b+=1
                    for nl in L[a:b]:
                        m=jre.search(nl.replace('*',''))
                        if m and (L[a].startswith('**')): j=m.group(0)[-30:]; break
            if not j and not l.startswith('|'):
                for k in range(i+1,min(i+9,len(L))):
                    nl=L[k]
                    if not nl.strip() or (nl.startswith('- ') and not l.startswith('  ')) or nl.startswith('#'): break
                    m=jre.search(nl.replace('*',''))
                    if m: j=m.group(0)[-30:]; break
            s=re.sub(r'\]\(https?://[^)]*\)',']',l)
            s=re.sub(r'https?://\S+','<u>',s)
            out[d].append({'f':tag,'h':heads[i][1] or heads[i][0],'j':j,'t':l.startswith('|'),'s':s[:220]})
with open(base+'/script/_tmp/contesto.json','w') as _f: json.dump(out,_f,ensure_ascii=False)
print(sum(len(v) for v in out.values()), sum(1 for v in out.values() if not v))
