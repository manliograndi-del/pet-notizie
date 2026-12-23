# -*- coding: utf-8 -*-
"""Seconda prova (ramo prova-fonti): dei siti scelti fra chi parla delle ditte, quanti titoli sul PET danno in 90 giorni e come si leggono.
Uso: python script/pesca_ditte2.py ."""
import json, os, re, sys, datetime as dt, urllib.parse as up, importlib.util
from concurrent.futures import ThreadPoolExecutor
B = sys.argv[1]; D = os.path.join(B, 'dati', 'prova-fonti'); sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
Q = dt.datetime.now(dt.timezone.utc) - dt.timedelta(90); EDZ = {'es-419': 'es-419', 'pt-BR': 'pt-419'}
VIS = {l.split()[-1] for l in open(os.path.join(B, 'dati', 'visti.txt'), encoding='utf-8') if l.strip()}
AZ = re.compile(F.AZIENDE.pattern + r'|Polisan|Selenis|Caiba|Nosoplas|Greiner|\bSGT\b|PDG Plast|Koksan|KÖKSAN|Dentis|Plastiverd', re.I)
def voci(b):
    tg = lambda e: e.tag.split('}')[-1].lower() if isinstance(e.tag, str) else ''; o = []
    for it in pf.radice(b).iter():
        if tg(it) not in ('item', 'entry'): continue
        f = {}
        for c in it: f.setdefault(tg(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f and d is None: d = pf.data(pf.testo(f[k]))
        o.append((d, F.pulisci(pf.testo(f.get('title'))), pf.testo(f.get('link')).strip(), F.pulisci(pf.testo(f.get('description')))[:300]))
    return o
def leggi(u):
    c, b, e = pf.leggi(u)
    if e: return e, []
    try: return 'ok', voci(b)
    except Exception: return 'non feed', []
def buoni(v, somm):
    r = {}
    for d, t, l, s in v:
        t2 = F.senza_testata(t)
        if d and d > Q and (F.PET.search(t2) or AZ.search(t2) or (somm and F.PET.search(s))): r[F.norma(t2)] = [d.date().isoformat(), t2, F.impronta('t:' + F.norma(t2)) in VIS or F.impronta('t:' + F.norma(t)) in VIS]
    return sorted(r.values(), reverse=True)
def prova(l):
    sito, hl, gl, q = l.strip().split('|', 3); r = dict(sito=sito)
    e, v = leggi('https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus('site:%s (%s) when:90d' % (sito, q)), hl, gl, gl, EDZ.get(hl, hl.split('-')[0])))
    r['google'] = [e, len(v), buoni(v, False)]
    for b in ('https://www.%s/' % sito, 'https://%s/' % sito):
        for p in ('feed/', 'rss', 'rss.xml', 'feed'):
            e, v = leggi(b + p)
            if v: r['feed'] = [b + p, len(v), buoni(v, True), max((x[0].isoformat()[:10] for x in v if x[0]), default='')]; break
        if 'feed' in r: break
    e, v = leggi('https://www.%s/?s=PET&feed=rss2' % sito); r['interna'] = [e, len(v), buoni(v, True)]
    return r
L = [l for l in open(os.path.join(D, 'ditte-prova2.txt'), encoding='utf-8') if l.strip() and l[0] != '#']
with ThreadPoolExecutor(8) as ex: out = list(ex.map(prova, L))
with open(os.path.join(D, 'ditte-prova2.json'), 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=0)
print(len(out))
