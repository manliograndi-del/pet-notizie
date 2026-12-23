# -*- coding: utf-8 -*-
"""Quarta prova (ramo prova-fonti): le fonti buone del registro che la raccolta non legge, cercate con «site:» su 90 giorni,
e il feed vero di Alimarket. Uso: python script/prova_registro.py ."""
import csv, datetime as dt, json, os, sys, time, urllib.parse as up
B = sys.argv[1]; sys.path.insert(0, os.path.join(B, 'script'))
D = os.path.join(B, 'dati', 'prova-fonti'); sys.argv = ['x', B]
import raccolta_giorno as R
with open(os.path.join(D, 'ricerche-registro.csv'), encoding='utf-8') as f: L = list(csv.DictReader(f))
inizio, out = R.OGGI - dt.timedelta(days=90), []
def prendi(nome, u):
    for _ in range(2):
        e, v = R.voci(u, inizio)
        if '429' not in str(e): break
        time.sleep(30)
    out.append(dict(ricerca=nome, esito=str(e), voci=[[x['data'], x['titolo'], x['link'], x['fonte_url']] for x in v]))
for u in ('https://www.alimarket.es/media/rss/envase.xml', 'https://www.alimarket.es/media/rss/sectores/alimentacion-aguas-envasadas.xml'): prendi(u, u)
for r in L:
    time.sleep(1.5); hl, gl = r['lingua'], r['paese']
    prendi(r['ricerca'], 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus(r['ricerca'] + ' when:90d'), hl, gl, gl, R.EDIZIONE.get(hl, hl.split('-')[0])))
with open(os.path.join(D, 'ricerche-registro.json'), 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=0)
print(len(out), sum(len(x['voci']) for x in out))
