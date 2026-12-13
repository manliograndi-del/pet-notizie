"""Fase B del piano P01: prova i feed del registro delle fonti.

Per ogni indirizzo di feed in fonti/registro-fonti.csv scarica il feed, conta gli
articoli degli ultimi 30 giorni, in tutto e con parole del PET, e scrive:
  - fonti/prova-feed.csv          una riga per indirizzo di feed
  - fonti/registro-fonti.csv      colonne nuove feed_* (una riga per sito)
Solo libreria standard di Python. Uso: python3 script/prova_feed.py <cartella del progetto>
"""
import csv, html, sys, re, os, ssl, gzip, io, datetime as dt, email.utils, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

GIORNI = 30
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
# Parole del PET. «PET» solo in maiuscolo e come parola intera (esclude «pet» = animali).
PAROLE = re.compile(r'(\bPET\b|\brPET\b|\bR-?PET\b|polyethylene terephthalate|polietilene tereftalato|'
    r'polyethylenterephthalat|polyéthylène téréphtalate|tereftalato de polietileno|\bpreforms?\b|'
    r'\bpreform[ae]\b|\bvorformling|\bpréforme|bottle-grade|PET-Flasche|bottiglie in plastica|'
    r'PETボトル|聚酯瓶|瓶片|페트병|\bПЭТ\b)', re.I)
PAROLE_CS = re.compile(r'\bPET\b|\b[rR]-?PET\b')   # sigla: «PET» deve essere maiuscola (anche RPET, R-PET)
def pet(testo):
    for m in PAROLE.finditer(testo):
        w = m.group(0)
        if w.lower() in ('pet', 'rpet', 'r-pet', 'rpet'):
            if PAROLE_CS.search(testo): return True
            continue
        return True
    return False

def data(s):
    if not s: return None
    s = s.strip()
    try:
        d = email.utils.parsedate_to_datetime(s)
    except Exception:
        d = None
    if d is None:
        for f in ('%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%S.%f%z', '%Y-%m-%dT%H:%M:%SZ', '%Y-%m-%d %H:%M:%S', '%Y-%m-%d'):
            try:
                d = dt.datetime.strptime(s.replace('Z', '+00:00') if '%z' in f else s, f); break
            except Exception:
                pass
    if d is None:
        m = re.match(r'(\d{4}-\d\d-\d\d)', s)
        if m: d = dt.datetime.strptime(m.group(1), '%Y-%m-%d')
    if d is not None and d.tzinfo is None: d = d.replace(tzinfo=dt.timezone.utc)
    return d

def testo(el):
    return ''.join(el.itertext()) if el is not None else ''

def radice(b):
    """Legge l'XML di un feed. Se è difettoso prova a ripararlo: attributi ripetuti nel primo
    elemento (packaging-journal.de, controllo del 2026-12-13) ed entità HTML che l'XML non conosce."""
    b = b.lstrip()
    try:
        return ET.fromstring(b)
    except ET.ParseError:
        t = b.decode('utf-8', 'replace')
        m = re.search(r'<(rss|feed|rdf:RDF)\b[^>]*>', t)
        if m:
            visti = set(); pezzi = []
            for a in re.finditer(r'\s+([\w:.-]+)\s*=\s*("[^"]*"|\'[^\']*\')', m.group(0)):
                if a.group(1) not in visti:
                    visti.add(a.group(1)); pezzi.append(f' {a.group(1)}={a.group(2)}')
            t = t[:m.start()] + '<' + m.group(1) + ''.join(pezzi) + '>' + t[m.end():]
        def ent(e):
            u = html.unescape(e.group(0))
            return u if u != e.group(0) else ''
        t = re.sub(r'&(?!(?:amp|lt|gt|quot|apos);)([A-Za-z]\w*);', ent, t)
        t = re.sub(r'^<\?xml[^>]*\?>', '', t)
        return ET.fromstring(t)

def leggi(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml, */*', 'Accept-Encoding': 'gzip'})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            b = r.read(5_000_000)
            if r.headers.get('Content-Encoding') == 'gzip': b = gzip.decompress(b)
            return r.status, b, ''
    except urllib.error.HTTPError as e:
        return e.code, b'', f'errore HTTP {e.code}'
    except Exception as e:
        return 0, b'', 'non raggiungibile: ' + type(e).__name__

def analizza(url, oggi):
    codice, b, err = leggi(url)
    r = dict(url=url, esito='', voci=0, voci_30g=0, pet_30g=0, ultimo='', esempio_pet='')
    if err:
        r['esito'] = err; return r
    try:
        root = radice(b)
    except ET.ParseError:
        r['esito'] = 'non è un feed (pagina HTML o XML rotto)'; return r
    tag = lambda e: e.tag.split('}')[-1].lower()
    items = [e for e in root.iter() if tag(e) in ('item', 'entry')]
    r['voci'] = len(items)
    if not items:
        r['esito'] = 'feed vuoto'; return r
    date = []
    for it in items:
        figli = {tag(c): c for c in it}
        d = None
        for k in ('pubdate', 'published', 'updated', 'date', 'issued', 'created'):
            if k in figli:
                d = data(testo(figli[k]))
                if d: break
        titolo = testo(figli.get('title'))
        corpo = testo(figli.get('description')) + ' ' + testo(figli.get('summary')) + ' ' + ' '.join(testo(c) for c in it if tag(c) == 'category')
        if d: date.append(d)
        if d and (oggi - d).days <= GIORNI and d <= oggi + dt.timedelta(days=2):
            r['voci_30g'] += 1
            if pet(titolo + ' ' + corpo):
                r['pet_30g'] += 1
                if not r['esempio_pet']: r['esempio_pet'] = re.sub(r'\s+', ' ', titolo).strip()[:120]
    if date: r['ultimo'] = max(d for d in date if d <= oggi + dt.timedelta(days=2)).date().isoformat() if any(d <= oggi + dt.timedelta(days=2) for d in date) else ''
    if not date: r['esito'] = 'voci senza data'
    elif r['voci_30g'] == 0: r['esito'] = 'fermo (nessuna voce negli ultimi 30 giorni)'
    else: r['esito'] = 'vivo'
    return r

def main(base):
    oggi = dt.datetime.now(dt.timezone.utc)
    reg = os.path.join(base, 'fonti', 'registro-fonti.csv')
    righe = list(csv.DictReader(open(reg, encoding='utf-8-sig')))
    lavori = [(r['dominio'], u) for r in righe for u in r['feed'].split() if u.startswith('http')]
    with ThreadPoolExecutor(12) as ex:
        ris = list(ex.map(lambda x: (x[0], analizza(x[1], oggi)), lavori))
    campi = ['dominio', 'url', 'esito', 'voci', 'voci_30g', 'pet_30g', 'ultimo', 'esempio_pet']
    with open(os.path.join(base, 'fonti', 'prova-feed.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi); w.writeheader()
        for d, r in ris: w.writerow(dict(dominio=d, **r))
    unisci(base, oggi.date().isoformat())
    print(len(lavori), 'feed provati')

ORDINE = ['vivo', 'voci senza data', 'fermo', 'feed vuoto', 'non è un feed', 'errore', 'non raggiungibile']
def unisci(base, giorno=None):
    """Riporta il risultato migliore di ogni sito nelle colonne feed_* del registro."""
    p = os.path.join(base, 'fonti', 'prova-feed.csv')
    if not os.path.exists(p): return
    prova = list(csv.DictReader(open(p, encoding='utf-8-sig')))
    giorno = giorno or dt.date.fromtimestamp(os.path.getmtime(p)).isoformat()
    per = {}
    for r in prova: per.setdefault(r['dominio'], []).append(r)
    reg = os.path.join(base, 'fonti', 'registro-fonti.csv')
    righe = list(csv.DictReader(open(reg, encoding='utf-8-sig')))
    nuovi = ['feed_esito', 'feed_voci_30g', 'feed_pet_30g', 'feed_ultimo', 'feed_provato_il']
    campi = [c for c in righe[0].keys() if c not in nuovi]
    i = campi.index('feed') + 1
    campi = campi[:i] + nuovi + campi[i:]
    rango = lambda r: (next((k for k, o in enumerate(ORDINE) if r['esito'].startswith(o)), 9), -int(r['pet_30g'] or 0), -int(r['voci_30g'] or 0))
    for r in righe:
        for c in nuovi: r[c] = ''
        if r['dominio'] in per:
            g = sorted(per[r['dominio']], key=rango)
            b = g[0]
            r['feed_esito'] = b['esito'] + (f' (migliore di {len(g)} indirizzi)' if len(g) > 1 else '')
            r['feed_voci_30g'] = b['voci_30g']; r['feed_pet_30g'] = b['pet_30g']; r['feed_ultimo'] = b['ultimo']
            r['feed_provato_il'] = giorno
    with open(reg, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi); w.writeheader(); w.writerows(righe)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
