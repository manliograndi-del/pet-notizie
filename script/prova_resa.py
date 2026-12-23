# -*- coding: utf-8 -*-
"""Resa sul PET dei siti scelti (ramo prova-fonti). Due misure sugli ultimi 90 giorni:
 gn  = titoli sul PET che Google News ha per quel sito (site:dominio)
 wp  = articoli che il sito stesso dà cercando il PET nel suo feed di ricerca (WordPress: ?s=...&feed=rss2)
La seconda misura si fa anche sulle fonti già nel registro."""
import sys, os, json, re, csv, time, runpy, importlib.util, datetime as dt, urllib.parse as up
from concurrent.futures import ThreadPoolExecutor
B = sys.argv[1]; D = os.path.join(B, 'dati', 'prova-fonti'); sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
Q = dt.datetime.now(dt.timezone.utc) - dt.timedelta(90)
tg = lambda e: e.tag.split('}')[-1].lower() if isinstance(e.tag, str) else ''
P2 = re.compile(F.PET.pattern + r'|ПЭТ|plastic bottle|bottiglie di plastica|butelek PET')
def voci(u):
    c, b, e = pf.leggi(u)
    if e: return e, []
    try: root = pf.radice(b)
    except Exception: return 'non feed', []
    o = []
    for it in root.iter():
        if tg(it) not in ('item', 'entry'): continue
        f = {}
        for c in it: f.setdefault(tg(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f and not d: d = pf.data(pf.testo(f[k]))
        o.append((d, re.sub(r'\s+', ' ', pf.testo(f.get('title')))[:170], pf.testo(f.get('link')).strip(), re.sub('<[^>]+>', ' ', pf.testo(f.get('description')))[:500]))
    return 'ok', o
def gn(d):
    time.sleep(2)
    u = 'https://news.google.com/rss/search?hl=en-US&gl=US&ceid=US:en&q=' + up.quote_plus('site:%s (PET OR rPET OR preform OR "polyethylene terephthalate" OR 聚酯瓶片 OR PETボトル OR 페트병 OR ПЭТ) when:90d' % d)
    for k in range(3):
        e, v = voci(u)
        if '429' in e or '503' in e: time.sleep(45); continue
        break
    p = sorted({(x[0].date().isoformat() if x[0] else '', x[1]) for x in v if P2.search(x[1]) and not F.SPAM_T.search(x[1])}, reverse=True)
    return d, dict(gn_esito=e, gn_tot=len(v), gn_pet=len(p), gn_esempi=p[:8])
def wp(d):
    best = dict(wp_esito='no')
    for h in (d, 'www.' + d) if not d.startswith('www.') else (d,):
        tot = {}; ok = False
        for q in ('PET', 'rPET', 'preform'):
            e, v = voci('https://%s/?s=%s&feed=rss2' % (h, q))
            if e != 'ok':
                if q == 'PET': best = dict(wp_esito=e); break
                continue
            ok = True
            for x in v:
                if x[0] and x[0] > Q and (P2.search(x[1]) or P2.search(x[3])): tot[x[1]] = x
        if ok:
            p = sorted(((x[0].date().isoformat(), x[1], x[2]) for x in tot.values()), reverse=True)
            return d, dict(wp_esito='ok', wp_pet=len(p), wp_titoli=sum(bool(P2.search(x[1])) for x in p), wp_esempi=p[:8])
    return d, best
L = open(os.path.join(D, 'scelti-resa.txt')).read().split()
reg = [r['dominio'] for r in csv.DictReader(open(os.path.join(B, 'fonti', 'registro-fonti.csv'), encoding='utf-8-sig')) if r['ruolo'] == 'fonte-notizie' and '.' in r['dominio'] and '/' not in r['dominio'] and ' ' not in r['dominio']]
R = {d: {} for d in L}
with ThreadPoolExecutor(3) as a, ThreadPoolExecutor(24) as b:
    fw = b.map(wp, L); fr = b.map(wp, reg); fg = a.map(gn, L)
    for d, x in fw: R[d].update(x)
    G = {d: x for d, x in fr if x.get('wp_esito') == 'ok'}
    for d, x in fg: R[d].update(x)
json.dump(dict(scelti=R, registro_wp=G), open(os.path.join(D, 'resa.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(R), len(G))
