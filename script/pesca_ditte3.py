# -*- coding: utf-8 -*-
"""Terza prova (ramo prova-fonti): le ricerche per ditte e riviste nella forma esatta, su 90 e 3 giorni. Uso: python script/pesca_ditte3.py ."""
import csv, json, os, sys, time, urllib.parse as up, datetime as dt
B = sys.argv[1]; sys.path.insert(0, os.path.join(B, 'script'))
D = os.path.join(B, 'dati', 'prova-fonti'); sys.argv = ['x', B]
import raccolta_giorno as R
out = []
with open(os.path.join(D, 'ricerche-ditte.csv'), encoding='utf-8') as f: L = list(csv.DictReader(f))
for r in L:
    for g in (90, 3):
        time.sleep(2.5); hl, gl = r['lingua'], r['paese']
        u = 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus('%s when:%dd' % (r['ricerca'], g)), hl, gl, gl, R.EDIZIONE.get(hl, hl.split('-')[0]))
        for k in range(2):
            e, v = R.voci(u, R.OGGI - dt.timedelta(days=g))
            if '429' not in str(e): break
            time.sleep(45)
        out.append(dict(ricerca=r['ricerca'], giorni=g, esito=e, voci=[[x['data'], x['titolo'], R.dominio(x['fonte_url'])] for x in v]))
with open(os.path.join(D, 'ricerche-ditte.json'), 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=0)
print(len(out))
