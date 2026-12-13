"""Fase C del piano P01: raccoglie i titoli di un mese da due canali.

1. i feed del registro che la fase B ha trovato vivi (fonti/prova-feed.csv);
2. le ricerche salvate di Google News elencate in fonti/ricerche-google-news.csv.
Scrive dati/raccolta-AAAA-MM-GG.csv, una riga per titolo. Solo libreria standard.
Uso: py -3 script/raccolta_titoli.py . [etichetta]
Con l'etichetta il file si chiama raccolta-AAAA-MM-GG-etichetta.csv e non copre quello del giorno.
"""
import csv, sys, os, re, datetime as dt, urllib.parse, importlib.util
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

base = sys.argv[1] if len(sys.argv) > 1 else '.'
ETICHETTA = ('-' + sys.argv[2]) if len(sys.argv) > 2 else ''
_sp = importlib.util.spec_from_file_location('pf', os.path.join(base, 'script', 'prova_feed.py'))
pf = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(pf)
GIORNI = 30

def dominio(u):
    h = urllib.parse.urlparse(u).netloc.lower().split(':')[0]
    return h[4:] if h.startswith('www.') else h

def voci(url, oggi):
    cod, b, err = pf.leggi(url)
    if err: return err, []
    try: root = pf.radice(b)
    except ET.ParseError: return 'non è un feed', []
    tag = lambda e: e.tag.split('}')[-1].lower()
    out = []
    for it in (e for e in root.iter() if tag(e) in ('item', 'entry')):
        f = {}
        for c in it: f.setdefault(tag(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f:
                d = pf.data(pf.testo(f[k]))
                if d: break
        if not d or (oggi - d).days > GIORNI or d > oggi + dt.timedelta(days=2): continue
        link = pf.testo(f.get('link')).strip() or (f['link'].get('href', '') if 'link' in f else '')
        src = f.get('source')
        titolo = re.sub(r'\s+', ' ', pf.testo(f.get('title'))).strip()
        somm = re.sub(r'<[^>]+>', ' ', pf.testo(f.get('description')) + ' ' + pf.testo(f.get('summary')))
        somm = re.sub(r'\s+', ' ', somm).strip()[:300]
        out.append(dict(data=d.date().isoformat(), titolo=titolo, link=link,
                        fonte_nome=pf.testo(src).strip() if src is not None else '',
                        fonte_url=(src.get('url', '') if src is not None else ''),
                        sommario=somm, pet=int(pf.pet(titolo + ' ' + somm))))
    return 'ok', out

def main():
    oggi = dt.datetime.now(dt.timezone.utc)
    lavori = []
    for r in csv.DictReader(open(os.path.join(base, 'fonti', 'prova-feed.csv'), encoding='utf-8-sig')):
        if r['esito'].startswith('vivo') and 'news.google.com' not in r['url'] and 'bing.com' not in r['url']:
            lavori.append(('feed', r['dominio'], r['url']))
    for r in csv.DictReader(open(os.path.join(base, 'fonti', 'ricerche-google-news.csv'), encoding='utf-8-sig')):
        hl, gl = r['lingua'], r['paese']
        q = urllib.parse.quote_plus(r['ricerca'] + ' when:30d')
        url = f'https://news.google.com/rss/search?q={q}&hl={hl}&gl={gl}&ceid={gl}:{hl.split("-")[0]}'
        lavori.append(('google-news', r['ricerca'], url))
    import time
    def fai(x):
        canale, chi, url = x
        if canale == 'google-news': time.sleep(2)  # Google News respinge le raffiche
        esito, vv = voci(url, oggi)
        return canale, chi, url, esito, vv
    with ThreadPoolExecutor(4) as ex:
        ris = list(ex.map(fai, lavori))
    os.makedirs(os.path.join(base, 'dati'), exist_ok=True)
    nome = os.path.join(base, 'dati', f'raccolta-{oggi.date().isoformat()}{ETICHETTA}.csv')
    campi = ['canale', 'origine', 'fonte_dominio', 'fonte_nome', 'data', 'titolo', 'pet', 'link', 'sommario']
    n = 0; esiti = []
    with open(nome, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi); w.writeheader()
        for canale, chi, url, esito, vv in ris:
            esiti.append((canale, chi, esito, len(vv)))
            for v in vv:
                fd = dominio(v['fonte_url']) if v['fonte_url'] else (chi if canale == 'feed' else '')
                w.writerow(dict(canale=canale, origine=chi, fonte_dominio=fd, fonte_nome=v['fonte_nome'],
                                data=v['data'], titolo=v['titolo'], pet=v['pet'], link=v['link'], sommario=v['sommario']))
                n += 1
    with open(nome.replace('.csv', '-esiti.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f); w.writerow(['canale', 'origine', 'esito', 'voci_30g']); w.writerows(esiti)
    print(n, 'titoli da', len(lavori), 'canali; file', nome)

if __name__ == '__main__':
    main()
