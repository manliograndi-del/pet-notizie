# -*- coding: utf-8 -*-
"""Raccoglie i titoli di un periodo passato (per riempire l'archivio del sito).

Uso:  py -3 script/raccolta_periodo.py . 2026-09-13 2026-11-13
      py -3 script/raccolta_periodo.py . 2026-09-13 2026-12-13 fonti/ricerche-mondo.csv 30 mondo

Dopo le due date si possono dare: il file delle ricerche (se manca: fonti/ricerche-google-news.csv),
i giorni di ogni finestra (se manca: 15) e un'etichetta per il nome del file. Con l'etichetta si leggono
solo le ricerche di Google News e non i feed (i feed si leggono una volta sola, nel giro senza etichetta).

Due canali, come raccolta_titoli.py:
1. le ricerche di Google News, ripetute per finestre di giorni con «after:» e «before:»
   (ogni risposta di Google News ha al massimo 100 titoli: se una ricerca rende molto, finestre corte);
2. i feed vivi (fonti/prova-feed.csv): si tengono solo le voci che cadono nel periodo. Molti feed non vanno
   così indietro, quindi per i mesi passati quasi tutto arriva da Google News.
Scrive dati/raccolta-periodo-INIZIO_FINE.csv e il file -esiti.csv, poi li rilegge. Solo libreria standard.
"""
import csv, sys, os, re, time, datetime as dt, urllib.parse, importlib.util
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

base = sys.argv[1]
INIZIO = dt.date.fromisoformat(sys.argv[2])
FINE = dt.date.fromisoformat(sys.argv[3])
_sp = importlib.util.spec_from_file_location('pf', os.path.join(base, 'script', 'prova_feed.py'))
pf = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(pf)
ELENCO = sys.argv[4] if len(sys.argv) > 4 else os.path.join('fonti', 'ricerche-google-news.csv')
FINESTRA = int(sys.argv[5]) if len(sys.argv) > 5 else 15
ETICHETTA = sys.argv[6] if len(sys.argv) > 6 else ''
# Edizioni di Google News: per queste lingue il codice dell'edizione non è l'inizio del codice lingua.
EDIZIONE = {'es-419': 'es-419', 'pt-BR': 'pt-419', 'zh-CN': 'zh-Hans', 'zh-TW': 'zh-Hant'}


def dominio(u):
    h = urllib.parse.urlparse(u).netloc.lower().split(':')[0]
    return h[4:] if h.startswith('www.') else h


def finestre():
    a = INIZIO
    while a <= FINE:
        b = min(a + dt.timedelta(days=FINESTRA - 1), FINE)
        yield a, b
        a = b + dt.timedelta(days=1)


def voci(url):
    cod, b, err = pf.leggi(url)
    if err:
        return err, []
    try:
        root = pf.radice(b)
    except ET.ParseError:
        return 'non è un feed', []
    tag = lambda e: e.tag.split('}')[-1].lower()
    out = []
    for it in (e for e in root.iter() if tag(e) in ('item', 'entry')):
        f = {}
        for c in it:
            f.setdefault(tag(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f:
                d = pf.data(pf.testo(f[k]))
                if d:
                    break
        if not d or not (INIZIO <= d.date() <= FINE):
            continue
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
    lavori = []
    dove = {}      # ricerca -> (nazione, tema), per ritrovarli nel file dei titoli
    if not ETICHETTA:
        with open(os.path.join(base, 'fonti', 'prova-feed.csv'), encoding='utf-8-sig', newline='') as f:
            for r in csv.DictReader(f):
                if r['esito'].startswith('vivo') and 'news.google.com' not in r['url'] and 'bing.com' not in r['url']:
                    lavori.append(('feed', r['dominio'], r['url'], ''))
    with open(os.path.join(base, ELENCO), encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):
            hl, gl = r['lingua'], r['paese']
            dove[r['ricerca']] = (r.get('nazione', ''), r.get('tema', ''))
            for a, b in finestre():
                dopo = (a - dt.timedelta(days=1)).isoformat()
                prima = (b + dt.timedelta(days=1)).isoformat()
                q = urllib.parse.quote_plus('%s after:%s before:%s' % (r['ricerca'], dopo, prima))
                url = f'https://news.google.com/rss/search?q={q}&hl={hl}&gl={gl}&ceid={gl}:{EDIZIONE.get(hl, hl.split("-")[0])}'
                lavori.append(('google-news', r['ricerca'], url, a.isoformat()))

    def fai(x):
        canale, chi, url, fin = x
        if canale == 'google-news':
            time.sleep(2.5)          # Google News respinge le raffiche
        esito, vv = voci(url)
        if canale == 'google-news' and '429' in str(esito):
            time.sleep(45)
            esito, vv = voci(url)
        return canale, chi, fin, esito, vv

    with ThreadPoolExecutor(3) as ex:
        ris = list(ex.map(fai, lavori))

    nome = os.path.join(base, 'dati', 'raccolta-periodo-%s_%s%s.csv' % (INIZIO, FINE, '-' + ETICHETTA if ETICHETTA else ''))
    campi = ['canale', 'origine', 'nazione', 'tema', 'fonte_dominio', 'fonte_nome', 'data', 'titolo', 'pet', 'link', 'sommario']
    visti, n, esiti = set(), 0, []
    with open(nome, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for canale, chi, fin, esito, vv in ris:
            esiti.append((canale, chi, fin, esito, len(vv)))
            for v in vv:
                if v['link'] in visti:
                    continue
                visti.add(v['link'])
                fd = dominio(v['fonte_url']) if v['fonte_url'] else (chi if canale == 'feed' else '')
                w.writerow(dict(canale=canale, origine=chi, nazione=dove.get(chi, ('', ''))[0],
                                tema=dove.get(chi, ('', ''))[1], fonte_dominio=fd, fonte_nome=v['fonte_nome'],
                                data=v['data'], titolo=v['titolo'], pet=v['pet'], link=v['link'], sommario=v['sommario']))
                n += 1
    with open(nome.replace('.csv', '-esiti.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)
        w.writerow(['canale', 'origine', 'finestra', 'esito', 'voci'])
        w.writerows(esiti)

    with open(nome, encoding='utf-8-sig', newline='') as f:
        righe = list(csv.DictReader(f))
    assert len(righe) == n, 'il file riletto ha %d righe, ne aspettavo %d' % (len(righe), n)
    gn = [e for e in esiti if e[0] == 'google-news']
    print('file scritto e riletto: %s · %d titoli' % (nome, n))
    print('  da Google News: %d titoli · dai feed: %d titoli' % (
        sum(1 for r in righe if r['canale'] == 'google-news'), sum(1 for r in righe if r['canale'] == 'feed')))
    print('  ricerche Google News: %d richieste, %d riuscite, %d con zero titoli, %d fallite' % (
        len(gn), sum(1 for e in gn if e[3] == 'ok'), sum(1 for e in gn if e[3] == 'ok' and e[4] == 0),
        sum(1 for e in gn if e[3] != 'ok')))
    falliti = sorted(set(str(e[3]) for e in gn if e[3] != 'ok'))
    if falliti:
        print('  motivi dei fallimenti:', '; '.join(falliti)[:300])
    for a, b in finestre():
        print('  finestra dal %s: %d titoli' % (a, sum(1 for r in righe if a.isoformat() <= r['data'] <= b.isoformat())))
    print('  titoli con parole del PET: %d' % sum(1 for r in righe if r['pet'] == '1'))


if __name__ == '__main__':
    main()
