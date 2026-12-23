# -*- coding: utf-8 -*-
"""Secondo giro della pesca: quanto parla di PET, in dodici mesi, ogni sito scelto (Google News nella sua lingua).
Scrive dati/prova-fonti/pesca-resa.json. Uso: python script/pesca_resa.py ."""
import sys, os, json, re, time, urllib.parse as up, xml.etree.ElementTree as ET, importlib.util
from concurrent.futures import ThreadPoolExecutor
B = sys.argv[1]; D = os.path.join(B, 'dati', 'prova-fonti'); sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
EDZ = {'es-419': 'es-419', 'pt-BR': 'pt-419'}
P = re.compile(F.PET.pattern + r'|\bПЭТФ?\b|พลาสติก|페트|кауц|kaucyjn|zálohov|palack|플라스틱')
def uno(r):
    d, hl, gl, q = r; time.sleep(1)
    u = 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus('site:%s (%s) when:1y' % (d, q)), hl, gl, gl, EDZ.get(hl, hl.split('-')[0]))
    c, b, e = pf.leggi(u)
    if e: return d, dict(esito=e)
    v = []
    for it in pf.radice(b).iter('item'):
        t = F.senza_testata(it.findtext('title') or ''); g = pf.data(it.findtext('pubDate'))
        v.append((g.date().isoformat() if g else '', t))
    p = sorted({x for x in v if P.search(x[1])}, reverse=True)
    return d, dict(esito='ok', tot=len(v), pet=len(p), esempi=p[:10])
L = [l.rstrip('\n').split('|') for l in open(os.path.join(D, 'pesca-scelti.txt'), encoding='utf-8') if l.count('|') == 3]
with ThreadPoolExecutor(4) as ex: R = dict(ex.map(uno, L))
with open(os.path.join(D, 'pesca-resa.json'), 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=0)
print(len(R))
