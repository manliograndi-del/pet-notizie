import json,csv,os,re,sys,collections
base=sys.argv[1]
C=json.load(open(base+'/script/_tmp/contesto.json'))
rows=list(csv.DictReader(open(base+'/fonti/registro-fonti-grezzo.csv',encoding='utf-8-sig')))
def tags(m):
    h=m['h'].lower(); t=set()
    if 'scartat' in h or 'non raggiung' in h or 'problemat' in h or 'non verific' in h: t.add('S')
    elif any(k in h for k in ['provat','consigliat','vive','riepilogo','schede','fonti','canali','strument']): t.add('P')
    if 'cited' in h or 'fatti' in h: t.add('C')
    if m['t']: t.add('T')
    return t
res={}
for r in rows:
    d=r['dominio']; M=C[d]
    T=collections.Counter(); J=[]
    for m in M:
        for x in tags(m): T[x]+=1
        if m['j']: J.append(m['f']+':'+re.sub(r'\s+',' ',m['j']))
    rep=[m for m in M if m['f']=='RAP']
    res[d]=dict(T=dict(T),J=J,rep=len(rep),files=sorted(set(m['f'] for m in M)))
with open(base+'/script/_tmp/sintesi.json','w') as _f: json.dump(res,_f,ensure_ascii=False)
print('in rapporto',sum(1 for v in res.values() if v['rep']))
print('con giudizio note',sum(1 for v in res.values() if v['J']))
print('solo C senza P/T/S/rep',sum(1 for v in res.values() if not v['rep'] and not v['J'] and not set(v['T'])&{'P','T','S'}))
for f in ['R07','R09','R12']:
    print(f, sum(1 for v in res.values() if any(j.startswith(f) for j in v['J'])))
