# -*- coding: utf-8 -*-
"""Raccolta di ogni mattina: i titoli nuovi da tutte le fonti, già ripuliti dal rumore.

Uso:  python script/raccolta_giorno.py . [AAAA-MM-GG] [giorni]

Gira sui server di GitHub (.github/workflows/raccolta.yml) perché dal cloud di Claude la rete è chiusa;
si può lanciare anche dal PC del committente (py -3 script/raccolta_giorno.py .).
Cinque canali:
1. le ricerche di Google News dei due elenchi (fonti/ricerche-google-news.csv e fonti/ricerche-mondo.csv),
   limitate agli ultimi giorni con «when:»;
2. i feed vivi del registro (fonti/prova-feed.csv);
3. le pagine novità dei produttori (fonti/aziende-novita.csv, lette con novita_aziende.py).
4. i grandi cinesi della resina (annunci in borsa e notizie di Rongsheng, letti con giganti_cina.py);
5. la ricerca interna: «PET» cercato dentro i siti di fonti/ricerca-interna.csv (feed di ricerca di WordPress,
   SITO/?s=PET&feed=rss2), ultimi dieci giorni: porta gli articoli che il feed normale ha già fatto scorrere via.
Un titolo già visto (dati/visti.txt: impronte di titolo e link) non torna. Quello che resta passa dal filtro
di script/filtro.py: via il rumore, dentro quello che parla di PET o di un'azienda del settore.
Scrive dati/giorno/AAAA-MM-GG-candidati.json (i titoli da leggere, gli esiti della raccolta e le chiusure
dei future cinesi trovate nei titoli), aggiunge le impronte nuove a dati/visti.txt e rilegge quello che ha
scritto. Se quasi tutte le ricerche falliscono lo dice negli esiti: non si ferma a metà.
Solo libreria standard.
"""
import csv, datetime as dt, importlib.util, json, os, re, sys, time, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

base = sys.argv[1] if len(sys.argv) > 1 else '.'


def oggi_a_roma():
    try:
        from zoneinfo import ZoneInfo
        return dt.datetime.now(ZoneInfo('Europe/Rome')).date()
    except Exception:
        return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)).date()


OGGI = dt.date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else oggi_a_roma()
GIORNI = int(sys.argv[3]) if len(sys.argv) > 3 else 3
DAL = OGGI - dt.timedelta(days=GIORNI)
EDIZIONE = {'es-419': 'es-419', 'pt-BR': 'pt-419', 'zh-CN': 'zh-Hans', 'zh-TW': 'zh-Hant'}


def modulo(nome, argv=None):
    """Carica un altro script della cartella come modulo (novita_aziende legge i suoi argomenti all'avvio)."""
    vecchi = sys.argv
    if argv:
        sys.argv = argv
    try:
        sp = importlib.util.spec_from_file_location(nome, os.path.join(base, 'script', nome + '.py'))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
    finally:
        sys.argv = vecchi
    return m


pf = modulo('prova_feed')
fl = modulo('filtro')


# titoli delle ricerche «ricerca» che parlano di enzimi o di riciclo chimico senza scrivere «PET»
ENZIMI = re.compile(r'PETase|plastic-eating|plastic-degrading|enzym|depolymeri[sz]|glycolysis|methanolysis', re.I)


def dominio(u):
    h = urllib.parse.urlparse(u).netloc.lower().split(':')[0]
    return h[4:] if h.startswith('www.') else h


def voci(url, dal=None):
    """Le voci di un feed con data fra DAL e OGGI (le voci senza data si scartano)."""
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
        if not d or not ((dal or DAL) <= d.date() <= OGGI + dt.timedelta(days=1)):
            continue
        link = pf.testo(f.get('link')).strip() or (f['link'].get('href', '') if 'link' in f else '')
        src = f.get('source')
        titolo = re.sub(r'\s+', ' ', pf.testo(f.get('title'))).strip()
        somm = fl.pulisci(pf.testo(f.get('description')) + ' ' + pf.testo(f.get('summary')))[:300]
        out.append(dict(data=min(d.date(), OGGI).isoformat(), titolo=titolo, link=link,
                        fonte_nome=pf.testo(src).strip() if src is not None else '',
                        fonte_url=(src.get('url', '') if src is not None else ''), sommario=somm))
    return 'ok', out


CHIUSURA = re.compile(r'(\d{1,2})月(\d{1,2})日(瓶片|PTA)期货收盘(上涨|下跌)([\d.]+)%，报([\d.]+)元')


def chiusura(titolo, link, fonte):
    """Dal titolo di una chiusura dei future cinesi (PET per bottiglie o PTA) ricava il numero del giorno."""
    m = CHIUSURA.search(titolo)
    if not m:
        return None
    mese, giorno = int(m.group(1)), int(m.group(2))
    anno = OGGI.year - 1 if mese > OGGI.month + 1 else OGGI.year
    try:
        d = dt.date(anno, mese, giorno)
    except ValueError:
        return None
    su = m.group(4) == '上涨'
    valore = '{:,}'.format(int(float(m.group(6)))).replace(',', '.')
    return {'nome': 'PET per bottiglie' if m.group(3) == '瓶片' else 'PTA', 'dove': 'future quotati in Cina',
            'valore': valore, 'unita': 'yuan per tonnellata',
            'variazione': ('+' if su else '−') + m.group(5).replace('.', ',') + '%', 'verso': 'su' if su else 'giu',
            'data': d.isoformat(), 'fonte': fonte, 'url': link, 'titolo_fonte': fl.senza_testata(titolo)}


def leggi_visti():
    p = os.path.join(base, 'dati', 'visti.txt')
    if not os.path.exists(p):
        return set()
    with open(p, encoding='utf-8') as f:
        return set(r.split()[-1] for r in f if r.strip())


def main():
    lavori, dove = [], {}
    for elenco in ('ricerche-google-news.csv', 'ricerche-mondo.csv'):
        with open(os.path.join(base, 'fonti', elenco), encoding='utf-8-sig', newline='') as f:
            for r in csv.DictReader(f):
                hl, gl = r['lingua'], r['paese']
                dove[r['ricerca']] = (r.get('nazione') or '', r.get('tema') or '')
                q = urllib.parse.quote_plus('%s when:%dd' % (r['ricerca'], GIORNI))
                url = f'https://news.google.com/rss/search?q={q}&hl={hl}&gl={gl}&ceid={gl}:{EDIZIONE.get(hl, hl.split("-")[0])}'
                lavori.append(('google-news', r['ricerca'], url))
    with open(os.path.join(base, 'fonti', 'prova-feed.csv'), encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):
            if r['esito'].startswith('vivo') and 'news.google.com' not in r['url'] and 'bing.com' not in r['url']:
                lavori.append(('feed', r['dominio'], r['url']))

    def fai(x):
        canale, chi, url = x
        if canale == 'google-news':
            time.sleep(2.5)          # Google News respinge le raffiche
        esito, vv = voci(url)
        if canale == 'google-news' and '429' in str(esito):
            time.sleep(45)
            esito, vv = voci(url)
        return canale, chi, esito, vv

    with ThreadPoolExecutor(3) as ex:
        ris = list(ex.map(fai, lavori))

    # pagine novità dei produttori
    az_lette, az_righe, az_errore = 0, [], ''
    try:
        na = modulo('novita_aziende', ['novita_aziende.py', base, str(max(GIORNI, 10))])
        with open(os.path.join(base, 'fonti', 'aziende-novita.csv'), encoding='utf-8-sig', newline='') as f:
            elenco = list(csv.DictReader(f))
        with ThreadPoolExecutor(8) as ex:
            for e, vv in ex.map(na.azienda, elenco):
                az_lette += 1 if vv else 0
                for canale, d, titolo, link in vv:
                    az_righe.append(dict(canale='azienda', origine=e['azienda'], nazione=e['sede'], tema=e['tipo'],
                                         fonte_dominio=dominio(link), fonte_nome=e['azienda'], data=d or '',
                                         titolo=titolo, sommario='', link=link))
    except Exception as err:          # un sito che cambia non deve fermare la raccolta
        az_errore = '%s: %s' % (type(err).__name__, err)

    # i grandi cinesi della resina: annunci in borsa (cninfo) e notizie di Rongsheng (script/giganti_cina.py)
    gc_esiti = {}
    try:
        gc = modulo('giganti_cina')
        gc_righe, gc_esiti = gc.tutto(max(GIORNI, 10), OGGI)
        for canale, d, titolo, link, azienda in gc_righe:
            az_righe.append(dict(canale='azienda', origine=azienda, nazione='Cina', tema='resina',
                                 fonte_dominio=dominio(link),
                                 fonte_nome=azienda + (' · annuncio in borsa' if canale == 'borsa' else ''),
                                 data=d, titolo=titolo, sommario='', link=link))
    except Exception as err:
        gc_esiti = {'errore': '%s: %s' % (type(err).__name__, err)}

    # la ricerca scientifica: articoli e preprint nuovi, feed di riviste, Phys.org (script/ricerca_scienza.py)
    sc_esiti = {}
    try:
        sc_righe, sc_esiti = modulo('ricerca_scienza').tutto(max(GIORNI, 10), OGGI)
        az_righe += sc_righe
    except Exception as err:
        sc_esiti = {'errore': '%s: %s' % (type(err).__name__, err)}

    # la ricerca interna: «PET» cercato dentro i siti che rispondono (fonti/ricerca-interna.csv)
    ri_esiti, ri_righe = {'siti': 0, 'riusciti': 0, 'falliti': []}, []
    try:
        with open(os.path.join(base, 'fonti', 'ricerca-interna.csv'), encoding='utf-8-sig', newline='') as f:
            siti = [r['dominio'] for r in csv.DictReader(f)]
        dal_interna = OGGI - dt.timedelta(days=max(GIORNI, 10))

        def dentro(d):
            for h in (d, 'www.' + d):
                esito, vv = voci('https://%s/?s=PET&feed=rss2' % h, dal_interna)
                if esito == 'ok':
                    break
            return d, esito, vv

        with ThreadPoolExecutor(12) as ex:
            for d, esito, vv in ex.map(dentro, siti):
                ri_esiti['siti'] += 1
                if esito == 'ok':
                    ri_esiti['riusciti'] += 1
                else:
                    ri_esiti['falliti'].append(d)
                ri_righe += [dict(canale='interna', origine=d, nazione='', tema='', fonte_dominio=d, fonte_nome='', data=v['data'],
                                  titolo=v['titolo'], sommario=v['sommario'], link=v['link']) for v in vv]
        ri_esiti['titoli'] = len(ri_righe)
    except Exception as err:
        ri_esiti['errore'] = '%s: %s' % (type(err).__name__, err)

    righe = []
    for canale, chi, esito, vv in ris:
        for v in vv:
            fd = dominio(v['fonte_url']) if v['fonte_url'] else (chi if canale == 'feed' else '')
            righe.append(dict(canale=canale, origine=chi, nazione=dove.get(chi, ('', ''))[0], tema=dove.get(chi, ('', ''))[1],
                              fonte_dominio=fd, fonte_nome=v['fonte_nome'], data=v['data'], titolo=v['titolo'],
                              sommario=v['sommario'], link=v['link']))
    righe += az_righe + ri_righe

    visti = leggi_visti()
    nuove_impronte, candidati, numeri, nuovi = [], [], {}, 0
    for x in righe:
        t = fl.pulisci(x['titolo'])
        if not t or not x['link']:
            continue
        ii = fl.impronte(t, x['link'])
        if any(i in visti for i in ii):
            continue
        nuovi += 1
        for i in ii:
            visti.add(i)
            nuove_impronte.append(i)
        c = chiusura(t, x['link'], fl.TESTATE.get(x['fonte_dominio']) or x['fonte_nome'] or x['fonte_dominio'])
        if c:                         # una chiusura dei future va nel numero del giorno, non fra le notizie
            if c['nome'] not in numeri or c['data'] > numeri[c['nome']]['data']:
                numeri[c['nome']] = c
            continue
        g = fl.giudica(t, x['sommario'], x['fonte_dominio'], pet_gia=pf.pet(t + ' ' + x['sommario']) or (x['canale'] in ('azienda', 'scienza') and x['tema'] != 'testata')
                       or (x['tema'] == 'ricerca' and bool(ENZIMI.search(t))))
        if not g:
            continue
        candidati.append(dict(x, titolo=t, forte=g[0], nome=g[1]))
    candidati.sort(key=lambda x: (x['data'] or '0000', x['forte'], x['titolo']), reverse=True)
    for n, x in enumerate(candidati):
        x['n'] = n

    gn = [r for r in ris if r[0] == 'google-news']
    fd = [r for r in ris if r[0] == 'feed']
    esiti = {
        'ricerche': len(gn), 'ricerche_riuscite': sum(1 for r in gn if r[2] == 'ok'),
        'ricerche_senza_titoli': sum(1 for r in gn if r[2] == 'ok' and not r[3]),
        'ricerche_fallite': sum(1 for r in gn if r[2] != 'ok'),
        'motivi_ricerche_fallite': sorted(set(str(r[2])[:80] for r in gn if r[2] != 'ok'))[:8],
        'feed': len(fd), 'feed_riusciti': sum(1 for r in fd if r[2] == 'ok'),
        'feed_falliti': sorted(r[1] for r in fd if r[2] != 'ok'),
        'aziende_lette': az_lette, 'aziende_errore': az_errore,
        'giganti_cina': gc_esiti, 'scienza': sc_esiti, 'ricerca_interna': ri_esiti,
        'titoli_letti': len(righe), 'titoli_nuovi': nuovi, 'candidati': len(candidati),
    }
    uscita = {'giorno': OGGI.isoformat(), 'dal': DAL.isoformat(),
              'raccolto_alle': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
              'esiti': esiti, 'numeri': sorted(numeri.values(), key=lambda c: c['nome']), 'candidati': candidati}

    os.makedirs(os.path.join(base, 'dati', 'giorno'), exist_ok=True)
    nome = os.path.join(base, 'dati', 'giorno', OGGI.isoformat() + '-candidati.json')
    if os.path.exists(nome):          # secondo giro nello stesso giorno: i candidati del primo non si perdono
        with open(nome, encoding='utf-8') as f:
            prima = json.load(f)
        uscita['candidati'] = prima['candidati'] + [dict(x, n=x['n'] + len(prima['candidati'])) for x in candidati]
        uscita['esiti']['candidati'] = len(uscita['candidati'])
        uscita['esiti']['giri'] = prima['esiti'].get('giri', 1) + 1
        gia = {c['nome']: c for c in prima.get('numeri', [])}
        for c in uscita['numeri']:
            if c['nome'] not in gia or c['data'] > gia[c['nome']]['data']:
                gia[c['nome']] = c
        uscita['numeri'] = sorted(gia.values(), key=lambda c: c['nome'])
    with open(nome, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(uscita, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(os.path.join(base, 'dati', 'visti.txt'), 'a', encoding='utf-8', newline='\n') as f:
        for i in nuove_impronte:
            f.write('%s %s\n' % (OGGI.isoformat(), i))

    # rilettura
    with open(nome, encoding='utf-8') as f:
        r = json.load(f)
    assert len(r['candidati']) == len(uscita['candidati']) and [c['n'] for c in r['candidati']] == list(range(len(r['candidati'])))
    assert all(i in leggi_visti() for i in nuove_impronte), 'impronte non scritte in dati/visti.txt'
    print('file scritto e riletto: %s' % nome)
    print('  ricerche Google News: %(ricerche)d, riuscite %(ricerche_riuscite)d, senza titoli %(ricerche_senza_titoli)d, '
          'fallite %(ricerche_fallite)d' % esiti)
    if esiti['motivi_ricerche_fallite']:
        print('  motivi:', '; '.join(esiti['motivi_ricerche_fallite']))
    print('  feed: %d, riusciti %d · produttori letti: %d %s' % (esiti['feed'], esiti['feed_riusciti'], az_lette, az_errore))
    print('  titoli letti %(titoli_letti)d · nuovi %(titoli_nuovi)d · candidati di questo giro %(n)d' % dict(esiti, n=len(candidati)))
    for c in uscita['numeri']:
        print('  numero: %(nome)s %(valore)s (%(variazione)s) del %(data)s' % c)


if __name__ == '__main__':
    main()
