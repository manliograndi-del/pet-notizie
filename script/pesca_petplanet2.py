# -*- coding: utf-8 -*-
"""Seconda prova sui nomi di PETplanet: resa in 90 giorni di riviste (site:), feed propri e ricerche per nome,
nella forma in cui entrerebbero nella raccolta. Uso: python script/pesca_petplanet2.py ."""
import csv, glob, json, os, re, sys, time, datetime as dt, urllib.parse as up, importlib.util
from concurrent.futures import ThreadPoolExecutor
B = sys.argv[1]; D = os.path.join(B, 'dati', 'prova-fonti'); sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
Q = dt.datetime.now(dt.timezone.utc) - dt.timedelta(90); EDZ = {'es-419': 'es-419', 'pt-BR': 'pt-419'}
VIS = {l.split()[-1] for l in open(os.path.join(B, 'dati', 'visti.txt'), encoding='utf-8') if l.strip()}
NOTI = set()
for p in glob.glob(os.path.join(B, 'dati', '*.csv')):
    with open(p, encoding='utf-8-sig') as f:
        for r in csv.reader(f): NOTI.update(F.norma(F.senza_testata(c)) for c in r if len(c) > 20)
NOMI = re.compile(r'Gneu|Polymetrix|Bo-?re-?tech|Sorema|Herbold|Petcore|Plastics Recyclers Europe|RecyClass|NAPCOR|Association of Plastic Recyclers|Niagara Bottling|'
                  r'gr3n|DePoly|Ioniqa|JEPLAN|Samsara Eco|Vöslauer|PET to PET|Forum Rezyklat|Interzero|Arca Continental|PetStar|PAGEV|Circular Plastics Australia|Cleanaway|'
                  r'Ganesha|Chemco|Race Eco|Hitesh|Varun Bev|SIAPI|Pegaso|Amut|Piovan|Moretto|東洋製罐|吉野工業|大日本印刷|北海製罐|Origin Materials|Avantium|Sustainea|IonKraft|Packamama|Paboco|'
                  r'ENVICCO|EcoBlue|ไทยเบฟ|BariQ|BEEAH|Agthia|DGrade|Coca-Cola Beverages Africa|Mohinani|Evergreen Recycling|Circularix|Republic Services|Blue Polymers|Cirrec|Faerch|4PET|Umincorp|'
                  r'Svensk Plast|Returpack|Plan Vale|Bericap|United Caps|Corvaglia|Enviroo|Viridor|Recoup|Coperion|BB Engineering|Reifenh|Tomra|Sesotec|Stadler|AMP Robotics|Suntory', re.I)
def leggi(u):
    for k in range(2):
        c, b, e = pf.leggi(u)
        if not (e and re.search('429|503', e)): break
        time.sleep(20)
    if e: return e, []
    tg = lambda e: e.tag.split('}')[-1].lower() if isinstance(e.tag, str) else ''; o = []
    try: root = pf.radice(b)
    except Exception: return 'non è un feed', []
    for it in root.iter():
        if tg(it) not in ('item', 'entry'): continue
        f = {}
        for c in it: f.setdefault(tg(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f and d is None: d = pf.data(pf.testo(f[k]))
        src = f.get('source'); o.append((d, F.pulisci(pf.testo(f.get('title'))), F.pulisci(pf.testo(f.get('description')))[:300], pf.testo(src) if src is not None else ''))
    return 'ok', o
def scegli(v, somm, tutti=False):
    r = {}
    for d, t, sm, src in v:
        t2 = F.senza_testata(t) if src else t
        if not d or d < Q or F.SPAM_T.search(t2): continue
        pet = bool(F.PET.search(t2) or (somm and F.PET.search(sm)))
        if tutti or pet or NOMI.search(t2) or F.AZIENDE.search(t2):
            noto = F.norma(t2) in NOTI or any(F.impronta('t:' + F.norma(x)) in VIS for x in (t, t2))
            r[F.norma(t2)] = [d.date().isoformat(), t2[:180], src, 'P' if pet else '-', 'noto' if noto else 'nuovo']
    return sorted(r.values(), reverse=True)
def google(q, hl, gl):
    time.sleep(0.6)
    return leggi('https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus(q + ' when:90d'), hl, gl, gl, EDZ.get(hl, hl.split('-')[0])))
def righe(n): return [l.strip() for l in open(os.path.join(D, n), encoding='utf-8') if l.strip()]
def sito(l):
    d, hl, gl = l.split('|'); e, v = google('site:%s (PET OR rPET OR ペットボトル)' % d if hl == 'ja' else 'site:%s (PET OR rPET OR preform)' % d, hl, gl)
    return dict(tipo='sito', q=d, esito=e, voci=len(v), titoli=scegli(v, False))
def feed(u):
    e, v = leggi(u); return dict(tipo='feed', q=u, esito=e, voci=len(v), titoli=scegli(v, True, True)[:15])
def ric(l):
    hl, gl, q = l.split('|', 2); e, v = google(q, hl, gl); return dict(tipo='ricerca', q=l, esito=e, voci=len(v), titoli=scegli(v, False))
with ThreadPoolExecutor(4) as ex: out = list(ex.map(sito, righe('petplanet2-siti.txt'))) + list(ex.map(ric, righe('petplanet2-ricerche.txt')))
with ThreadPoolExecutor(8) as ex: out += list(ex.map(feed, righe('petplanet2-feed.txt')))
with open(os.path.join(D, 'petplanet2.json'), 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=0)
print(len(out))
