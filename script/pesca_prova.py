# -*- coding: utf-8 -*-
"""Prova le ricerche e i feed appena aggiunti, come farebbe la raccolta del mattino ma su 30 giorni.
Scrive dati/prova-fonti/pesca-prova.json. Uso: python script/pesca_prova.py ."""
import csv, json, os, sys, time, datetime as dt, urllib.parse as up, importlib.util
B = sys.argv[1]; sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
L = lambda n: list(csv.DictReader(open(os.path.join(B, 'fonti', n), encoding='utf-8-sig')))
DAL = dt.datetime.now(dt.timezone.utc) - dt.timedelta(30); R = {}
def prova(k, u):
    time.sleep(1.5); c, b, e = pf.leggi(u)
    if e: R[k] = dict(esito=e); return
    v = []; n = 0
    for it in pf.radice(b).iter():
        if str(it.tag).split('}')[-1] not in ('item', 'entry'): continue
        f = {str(c.tag).split('}')[-1].lower(): c for c in it}
        d = next((x for x in (pf.data(pf.testo(f.get(k2))) for k2 in ('pubdate', 'published', 'updated', 'date')) if x), None)
        t = F.senza_testata(pf.testo(f.get('title'))); n += 1
        if d and d > DAL and (r in PIU or F.giudica(t, F.pulisci(pf.testo(f.get('description'))), up.urlparse(f['source'].get('url', '')).netloc if 'source' in f else '')):
            v.append((d.date().isoformat(), t, pf.testo(f.get('source')), pf.testo(f.get('link')).strip()))
    R[k] = dict(esito='ok', letti=n, buoni=len(v), titoli=sorted(v, reverse=True)[:25])
PIU = [dict(ricerca='site:infonegocios.com.py PET', lingua='es-419', paese='PY'), dict(ricerca='"Circular PET" Paraguay', lingua='es-419', paese='PY'), dict(ricerca='site:1obl.ru пластик завод Миасс', lingua='ru', paese='RU'), dict(ricerca='Миасский завод пластик флекса', lingua='ru', paese='RU')]
for r in L('ricerche-mondo.csv')[-11:-6] + PIU:
    hl, gl = r['lingua'], r['paese']; ed = hl if hl == 'es-419' else hl.split('-')[0]
    prova(r['ricerca'], 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus(r['ricerca'] + ' when:30d'), hl, gl, gl, ed))
with open(os.path.join(B, 'dati', 'prova-fonti', 'pesca-prova.json'), 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=0)
