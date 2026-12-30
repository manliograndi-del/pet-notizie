# -*- coding: utf-8 -*-
"""Quarta prova: ogni sito uscito dai nomi di PETplanet e non ancora letto, con due strade: ricerca site: su Google News
(nell'edizione della sua lingua) e ricerca interna di WordPress. Conta solo titoli degli ultimi 90 giorni con PET o con un nome del settore.
Uso: python script/pesca_petplanet4.py . PARTE PARTI   (legge dati/prova-fonti/petplanet4-siti.tsv: dominio, hl, gl)"""
import json, os, re, sys, importlib.util
from concurrent.futures import ThreadPoolExecutor
B, N, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
D = os.path.join(B, 'dati', 'prova-fonti')
src = open(os.path.join(B, 'script', 'pesca_petplanet2.py'), encoding='utf-8').read().split('with ThreadPoolExecutor(4)')[0]
exec(src)   # stesse funzioni: leggi, google, scegli
with open(os.path.join(D, 'petplanet4-siti.tsv'), encoding='utf-8') as f:
    righe_s = [l.rstrip('\n').split('\t') for l in f if l.strip()][N::K]
PAROLA = {'ja': 'PET OR rPET OR ペットボトル', 'zh-CN': 'PET OR 聚酯 OR 瓶片', 'ko': 'PET OR 페트'}
def uno(r):
    d, hl, gl = r
    e, v = google('site:%s (%s)' % (d, PAROLA.get(hl, 'PET OR rPET OR preform')), hl, gl)
    o = dict(q=d, hl=hl, gl=gl, google=e, g_voci=len(v), g_titoli=scegli(v, False))
    for base in ('https://www.%s/' % d, 'https://%s/' % d):
        e2, v2 = leggi(base + '?s=PET&feed=rss2')
        if e2 == 'ok': break
    o.update(interna=e2, i_voci=len(v2), i_titoli=scegli(v2, False))
    return o
with ThreadPoolExecutor(5) as ex: out = list(ex.map(uno, righe_s))
p = os.path.join(D, 'petplanet4-%d.json' % N)
with open(p, 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=0)
with open(p, encoding='utf-8') as f: print(len(json.load(f)))
