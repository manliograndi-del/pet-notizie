# -*- coding: utf-8 -*-
"""Prova un elenco di ricerche di Google News nella forma esatta in cui sono scritte.

Uso:  py -3 script/prova_ricerche.py . fonti/ricerche-mondo-prova.csv [giorni] [etichetta]

Per ogni riga del file (colonne: ricerca, lingua, paese, tema, nazione) chiede a Google News i titoli
degli ultimi giorni (30 se non si dice altro) e scrive:
  dati/prova-ricerche-AAAA-MM-GG.csv         una riga per titolo
  dati/prova-ricerche-AAAA-MM-GG-esiti.csv   una riga per ricerca: titoli, titoli con parole del PET, testate
Va lanciato sul PC (dal cloud la rete è chiusa). Solo libreria standard.
"""
import csv, sys, os, re, time, datetime as dt, urllib.parse, importlib.util
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

base = sys.argv[1]
ELENCO = os.path.join(base, sys.argv[2])
GIORNI = int(sys.argv[3]) if len(sys.argv) > 3 else 30
ETICHETTA = ('-' + sys.argv[4]) if len(sys.argv) > 4 else ''
_sp = importlib.util.spec_from_file_location('pf', os.path.join(base, 'script', 'prova_feed.py'))
pf = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(pf)
EDIZIONE = {'es-419': 'es-419', 'pt-BR': 'pt-419', 'zh-CN': 'zh-Hans', 'zh-TW': 'zh-Hant'}


def indirizzo(ricerca, hl, gl):
    q = urllib.parse.quote_plus('%s when:%dd' % (ricerca, GIORNI))
    return 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (q, hl, gl, gl, EDIZIONE.get(hl, hl.split('-')[0]))


def dominio(u):
    h = urllib.parse.urlparse(u).netloc.lower().split(':')[0]
    return h[4:] if h.startswith('www.') else h


def voci(url):
    cod, b, err = pf.leggi(url)
    if err:
        return str(err), []
    try:
        root = pf.radice(b)
    except ET.ParseError:
        return 'non è un feed', []
    tag = lambda e: e.tag.split('}')[-1].lower()
    out = []
    for it in (e for e in root.iter() if tag(e) == 'item'):
        f = {}
        for c in it:
            f.setdefault(tag(c), c)
        d = pf.data(pf.testo(f.get('pubdate')))
        src = f.get('source')
        titolo = re.sub(r'\s+', ' ', pf.testo(f.get('title'))).strip()
        out.append(dict(data=d.date().isoformat() if d else '', titolo=titolo, link=pf.testo(f.get('link')).strip(),
                        fonte_nome=pf.testo(src).strip() if src is not None else '',
                        fonte_dominio=dominio(src.get('url', '')) if src is not None else '',
                        pet=int(pf.pet(titolo))))
    return 'ok', out


def main():
    with open(ELENCO, encoding='utf-8-sig', newline='') as f:
        ricerche = list(csv.DictReader(f))

    def fai(r):
        time.sleep(2.5)
        url = indirizzo(r['ricerca'], r['lingua'], r['paese'])
        esito, vv = voci(url)
        if '429' in esito:
            time.sleep(45)
            esito, vv = voci(url)
        return r, esito, vv

    with ThreadPoolExecutor(3) as ex:
        ris = list(ex.map(fai, ricerche))
    oggi = dt.date.today().isoformat()
    nome = os.path.join(base, 'dati', 'prova-ricerche-%s%s.csv' % (oggi, ETICHETTA))
    campi = ['nazione', 'tema', 'ricerca', 'fonte_dominio', 'fonte_nome', 'data', 'titolo', 'pet', 'link']
    n = 0
    with open(nome, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for r, esito, vv in ris:
            for v in vv:
                w.writerow(dict(nazione=r.get('nazione', ''), tema=r['tema'], ricerca=r['ricerca'], **v))
                n += 1
    with open(nome.replace('.csv', '-esiti.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(['nazione', 'tema', 'ricerca', 'esito', 'titoli', 'con_parole_pet', 'testate'])
        for r, esito, vv in ris:
            w.writerow([r.get('nazione', ''), r['tema'], r['ricerca'], esito, len(vv), sum(v['pet'] for v in vv),
                        len(set(v['fonte_dominio'] for v in vv))])
    with open(nome, encoding='utf-8-sig', newline='') as f:
        assert len(list(csv.DictReader(f))) == n
    print('file scritto e riletto: %s · %d titoli da %d ricerche' % (nome, n, len(ricerche)))
    print('nazione | tema | esito | titoli | con parole PET | testate')
    for r, esito, vv in ris:
        print('%s | %s | %s | %d | %d | %d' % (r.get('nazione', ''), r['tema'], esito, len(vv), sum(v['pet'] for v in vv),
                                             len(set(v['fonte_dominio'] for v in vv))))


if __name__ == '__main__':
    main()
