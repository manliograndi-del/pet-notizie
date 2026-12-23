# -*- coding: utf-8 -*-
"""Legge le pagine «novità» dei siti dei produttori (edizione mondiale) in fonti/aziende-novita.csv.

Uso:  py -3 script/novita_aziende.py . [giorni]        (giorni indietro da tenere: 95 se non si dice altro)

Per ogni azienda prova, in ordine:
1. il feed scritto nel file, poi i feed dichiarati dalla pagina delle novità, poi gli indirizzi di feed più comuni;
2. se nessun feed è vivo, legge la pagina e ne ricava i titoli (i link che puntano agli articoli) e,
   dove si trova vicino al link o nel suo indirizzo, la data;
3. se la pagina indicata non risponde, cerca nella prima pagina del sito un link a «news», «press», «media»…
Nella colonna «feed» del file, oltre ai feed, si possono scrivere (separati da spazi) queste indicazioni:
  wp:INDIRIZZO|PEZZO     l'archivio degli articoli di WordPress (…/wp-json/wp/v2/posts); tiene i link che contengono PEZZO
  mappa:INDIRIZZO|PEZZO  la mappa del sito (sitemap.xml): apre le pagine nuove il cui indirizzo contiene PEZZO
  pagina:INDIRIZZO       una seconda pagina di notizie da leggere come la prima
  data:dopo              nella pagina la data sta sempre dopo il titolo (se no si prende la più vicina)
  data:serve             si tengono solo i titoli con la data (se no quelli senza data passano una volta)
I titoli trovati così si aggiungono a quelli del feed o della pagina.
Scrive:
  dati/novita-aziende-AAAA-MM-GG.csv         una riga per titolo (data vuota se la pagina non la mostra)
  fonti/prova-novita-aziende.csv             una riga per azienda: che cosa ha funzionato
Va lanciato sul PC (dal cloud la rete è chiusa). Solo libreria standard.
"""
import csv, sys, os, re, html, json, datetime as dt, urllib.parse, importlib.util
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

base = sys.argv[1]
GIORNI = int(sys.argv[2]) if len(sys.argv) > 2 else 95
_sp = importlib.util.spec_from_file_location('pf', os.path.join(base, 'script', 'prova_feed.py'))
pf = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(pf)
OGGI = dt.date.today()
DAL = OGGI - dt.timedelta(days=GIORNI)

PAROLA_NOVITA = re.compile(r'(news|press|media|blog|stories|story|article|insight|update|release|aktuell|presse|'
                           r'noticias|notizie|actualit|comunicad|haber|duyuru)', re.I)
MESI = {m: i for i, nomi in enumerate([
    ('jan', 'gen', 'ene', 'janv', 'oca'), ('feb', 'fev', 'fév', 'şub'), ('mar', 'mär', 'mrz'), ('apr', 'abr', 'avr', 'nis'),
    ('may', 'mag', 'mai', 'maj'), ('jun', 'giu', 'juin', 'haz'), ('jul', 'lug', 'juil', 'tem'), ('aug', 'ago', 'août', 'aoû', 'ağu'),
    ('sep', 'set', 'eyl'), ('oct', 'ott', 'okt', 'out', 'eki'), ('nov', 'kas'), ('dec', 'dic', 'dez', 'déc', 'ara')], 1) for m in nomi}
RE_DATE = [
    (re.compile(r'\b(20\d\d)[-/.](\d{1,2})[-/.](\d{1,2})\b'), lambda m: (int(m[1]), int(m[2]), int(m[3]))),
    (re.compile(r'\b(\d{1,2})[./-](\d{1,2})[./-](20\d\d)\b'), lambda m: (int(m[3]), int(m[2]), int(m[1]))),
    (re.compile(r'\b(\d{1,2})\.?\s+([A-Za-zÀ-ÿşğ]{3,})\.?,?\s+(20\d\d)\b'), lambda m: (int(m[3]), mese(m[2]), int(m[1]))),
    # date spagnole e portoghesi: 18 de junio de 2026
    (re.compile(r'\b(\d{1,2})\s+de\s+([A-Za-zÀ-ÿ]{3,})\s+(?:de|del)\s+(20\d\d)\b', re.I), lambda m: (int(m[3]), mese(m[2]), int(m[1]))),
    (re.compile(r'\b([A-Za-zÀ-ÿşğ]{3,})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(20\d\d)\b'), lambda m: (int(m[3]), mese(m[1]), int(m[2]))),
    # date cinesi e giapponesi: 2025年12月3日
    (re.compile(r'(?<!\d)(20\d\d)\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日'), lambda m: (int(m[1]), int(m[2]), int(m[3]))),
]
RE_MESE_ANNO = re.compile(r'^([A-Za-zÀ-ÿ]{3,})\s+(20\d\d)\s+\S')   # «September 2026 Selenis acquires…»: solo mese e anno
RE_CJK = re.compile(r'[\u4e00-\u9fff]')   # caratteri cinesi: un titolo di 8 caratteri vale una frase intera


def mese(nome):
    n = nome.lower()
    for k in (n[:4], n[:3]):
        if k in MESI:
            return MESI[k]
    return 0


def date_in(testo):
    """Tutte le date plausibili nel testo: lista di (inizio, fine, AAAA-MM-GG)."""
    out = []
    for rx, f in RE_DATE:
        for m in rx.finditer(testo):
            try:
                a, me, g = f(m)
                d = dt.date(a, me, g)
            except (ValueError, TypeError):
                continue
            if dt.date(2015, 1, 1) <= d <= OGGI + dt.timedelta(days=2):
                out.append((m.start(), m.end(), d.isoformat()))
    return sorted(out)


def solo_mese(titolo):
    """Titolo che comincia con mese e anno. Mese vecchio: il primo di quel mese, così esce dalla finestra.
    Mese in corso o precedente: '' (il giorno non si sa e non si inventa). None se il titolo non comincia così."""
    m = RE_MESE_ANNO.match(titolo)
    if not m or not mese(m[1]):
        return None
    a, me = int(m[2]), mese(m[1])
    return '' if (OGGI.year * 12 + OGGI.month) - (a * 12 + me) <= 1 else '%04d-%02d-01' % (a, me)


def data_vicina(testo, inizio, fine, solo_dopo=False):
    """La data più vicina a un link: prima dentro il link, poi la più vicina fra quelle subito prima e subito dopo."""
    dentro = date_in(testo[inizio:fine])
    if dentro:
        return dentro[0][2]
    dopo = date_in(testo[fine:fine + (2500 if solo_dopo else 600)])
    if solo_dopo:
        return dopo[0][2] if dopo else ''
    prima = date_in(testo[max(0, inizio - 600):inizio])
    lung = min(600, inizio)
    scelte = []
    if dopo:
        scelte.append((dopo[0][0], dopo[0][2]))
    if prima:
        scelte.append((lung - prima[-1][1], prima[-1][2]))
    return min(scelte)[1] if scelte else ''


def pulito(s):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S | re.I)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def sito(u):
    h = urllib.parse.urlparse(u).netloc.lower().split(':')[0]
    return h[4:] if h.startswith('www.') else h


def pagina(url):
    cod, b, err = pf.leggi(url)
    if err:
        return '', err
    m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
    try:
        return b.decode(m.group(1).decode() if m else 'utf-8', 'replace'), ''
    except LookupError:
        return b.decode('utf-8', 'replace'), ''


def voci_feed(url):
    """Voci di un feed: ('ok' o il motivo, lista di (data, titolo, link))."""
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
        link = pf.testo(f.get('link')).strip() or (f['link'].get('href', '') if 'link' in f else '')
        titolo = re.sub(r'\s+', ' ', pf.testo(f.get('title'))).strip()
        if titolo:
            out.append((d.date().isoformat() if d else '', titolo, link))
    return ('ok' if out else 'feed vuoto'), out


def feed_dichiarati(testo, url):
    out = []
    for m in re.finditer(r'<link\b[^>]*>', testo, re.I):
        t = m.group(0)
        if re.search(r'type=["\']application/(rss|atom)\+xml', t, re.I) and 'comments' not in t.lower():
            h = re.search(r'href=["\']([^"\']+)', t)
            if h:
                out.append(urllib.parse.urljoin(url, html.unescape(h.group(1))))
    return out


def titoli_pagina(testo, url, solo_dopo=False):
    """Link agli articoli in una pagina di novità: lista di (data, titolo, link)."""
    qui = urllib.parse.urlparse(url)
    radice_novita = qui.path.rstrip('/')
    radice_novita = re.sub(r'\.(html?|php|aspx?|do)$', '', radice_novita)
    out, visti = [], set()
    for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', testo, re.S | re.I):
        h = re.search(r'href=["\']([^"\'#]+)', m.group(1))
        if not h:
            continue
        link = urllib.parse.urljoin(url, html.unescape(h.group(1)).strip())
        p = urllib.parse.urlparse(link)
        if p.scheme not in ('http', 'https') or sito(link) != sito(url):
            continue
        percorso = p.path.rstrip('/')
        if percorso == qui.path.rstrip('/') and not p.query:
            continue
        dentro = radice_novita and percorso.startswith(radice_novita) and len(percorso) > len(radice_novita) + 3
        # articoli numerati, come /1595.html (Newamstar) o /titolo-dell-articolo_n88 (Huayan)
        numerato = re.search(r'^/\d+\.html?$|_n\d+$', percorso)
        if not (dentro or PAROLA_NOVITA.search(percorso) or re.search(r'/20\d\d/', percorso) or numerato):
            continue
        titolo = pulito(m.group(2))
        if not titolo:
            t = re.search(r'(?:title|aria-label)=["\']([^"\']+)', m.group(1))
            titolo = html.unescape(t.group(1)).strip() if t else ''
        frase = 25 <= len(titolo) <= 220 and len(titolo.split()) >= 4
        cinese = len(RE_CJK.findall(titolo)) >= 8 and len(titolo) <= 220
        if not (frase or cinese):
            continue
        if link in visti:
            continue
        visti.add(link)
        d = solo_mese(titolo)
        senza_giorno = d is not None
        if not senza_giorno:
            d = data_vicina(testo, m.start(), m.end(), solo_dopo)
        if not d and not senza_giorno:
            u = re.search(r'/(20\d\d)/(\d{1,2})(?:/(\d{1,2}))?/', p.path + '/')
            if u:
                try:
                    d = dt.date(int(u[1]), int(u[2]), int(u[3] or 1)).isoformat()
                except ValueError:
                    d = ''
        out.append((d, titolo[:200], link))
    return out


def cerca_pagina_novita(home_testo, home_url):
    """Nella prima pagina del sito, i link che sembrano la sezione delle novità (al massimo tre)."""
    cand = []
    for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', home_testo, re.S | re.I):
        h = re.search(r'href=["\']([^"\'#]+)', m.group(1))
        if not h:
            continue
        link = urllib.parse.urljoin(home_url, html.unescape(h.group(1)).strip())
        if sito(link) != sito(home_url):
            continue
        scritta = pulito(m.group(2))
        if len(scritta) <= 30 and (PAROLA_NOVITA.search(scritta) or PAROLA_NOVITA.search(urllib.parse.urlparse(link).path)):
            if link not in cand:
                cand.append(link)
    cand.sort(key=lambda u: (0 if re.search(r'news|press|noticias|aktuell|haber', u, re.I) else 1, len(u)))
    return cand[:3]


def voci_wp(ind, pezzo):
    """Gli articoli più recenti dall'archivio WordPress: lista di (data, titolo, link)."""
    cod, b, err = pf.leggi(ind + '?per_page=30&_fields=date,title,link')
    if err:
        return err, []
    try:
        out = [(p['date'][:10], pulito(p['title']['rendered']), p['link']) for p in json.loads(b) if pezzo in p['link']]
    except (ValueError, KeyError, TypeError):
        return 'risposta non riconosciuta', []
    return ('ok' if out else 'nessun articolo'), out


def voci_mappa(ind, pezzo, massimo=12):
    """Le pagine nuove dalla mappa del sito. La data della mappa dice solo quando la pagina è stata toccata: se la pagina
    ne mostra una sua, vale quella (Amcor ritocca in blocco comunicati di anni prima)."""
    def leggi_mappa(u):
        cod, b, err = pf.leggi(u)
        return ('', err) if err else (b.decode('utf-8', 'replace'), '')
    x, err = leggi_mappa(ind)
    if err:
        return err, []
    testi = [x]
    figlie = [html.unescape(m) for m in re.findall(r'<sitemap>.*?<loc>\s*([^<]+?)\s*</loc>', x, re.S)]
    testi += [leggi_mappa(f)[0] for f in figlie[:15]]
    trovate = {}
    for y in testi:
        for blocco in re.findall(r'<url>(.*?)</url>', y, re.S):
            l = re.search(r'<loc>\s*([^<]+?)\s*</loc>', blocco)
            d = re.search(r'<lastmod>\s*(\d{4}-\d\d-\d\d)', blocco)
            if l and d and pezzo in l[1] and d[1] >= DAL.isoformat():
                trovate[html.unescape(l[1])] = d[1]
    out = []
    for link, d in sorted(trovate.items(), key=lambda v: v[1], reverse=True)[:massimo]:
        t, e = pagina(link)
        if e:
            continue
        og = re.search(r'<meta[^>]+property=["\']og:title["\'][^>]*content="([^"]+)"', t, re.I) or re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S | re.I) \
            or re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
        titolo = pulito(og[1]) if og else ''
        pub = re.search(r'(?:article:published_time|"datePublished")["\']?[^>\d]{0,40}(20\d\d-\d\d-\d\d)', t)
        corpo = t[t.lower().find('<h1'):] if '<h1' in t.lower() else t
        sua = pub[1] if pub else next((v[2] for v in date_in(pulito(corpo)[:1500])), '')
        d = sua or d
        if titolo and d >= DAL.isoformat():
            out.append((d, titolo[:200], link))
    return 'ok', out


def azienda(r):
    """La lettura di base più le indicazioni speciali (wp:, mappa:, pagina:) scritte nella colonna «feed»."""
    parti = r['feed'].split()
    e, voci = azienda_base(r, 'data:dopo' in parti)
    gia = {v[3] for v in voci}
    for p in parti:
        canale, _, resto = p.partition(':')
        if canale not in ('wp', 'mappa', 'pagina'):
            continue
        ind, _, pezzo = resto.partition('|')
        if canale == 'wp':
            esito, vv = voci_wp(ind, pezzo)
        elif canale == 'mappa':
            esito, vv = voci_mappa(ind, pezzo)
        else:
            t, err = pagina(ind)
            esito, vv = err or 'ok', titoli_pagina(t, ind) if t else []
        vv = [v for v in vv if (not v[0] or v[0] >= DAL.isoformat()) and v[2] not in gia]
        gia |= {v[2] for v in vv}
        voci += [(canale,) + tuple(v) for v in vv]
        e['passi'] = ' · '.join(x for x in (e['passi'], '%s: %s, %d titoli' % (canale, esito, len(vv))) if x)
        if vv:
            e['esito'] = 'letta (%s)' % canale if not e['titoli'] else e['esito'] + ' + ' + canale
            e['titoli'] += len(vv)
            e['con_data'] += len([v for v in vv if v[0]])
            e['ultimo'] = max([e['ultimo']] + [v[0] for v in vv])
    if 'data:serve' in parti:
        voci = [v for v in voci if v[1]]
        e['titoli'] = len(voci)
    return e, voci


def azienda_base(r, solo_dopo=False):
    nome, url = r['azienda'], r['pagina'].strip()
    home = '%s://%s/' % urllib.parse.urlparse(url)[:2]
    passi = []
    # 1. feed
    feed = [u for u in r['feed'].split() if u.startswith('http')]
    testo, err = pagina(url)
    if err:
        passi.append('pagina indicata: ' + err)
        t_home, e_home = pagina(home) if url != home else ('', err)
        if e_home:
            passi.append('prima pagina: ' + e_home)
        else:
            for u in cerca_pagina_novita(t_home, home):
                testo, err = pagina(u)
                if not err:
                    url = u
                    passi.append('trovata dalla prima pagina: ' + u)
                    break
            if err and t_home:
                testo, err, url = t_home, '', home
                passi.append('uso la prima pagina')
    if testo:
        feed += [u for u in feed_dichiarati(testo, url) if u not in feed]
    for u in (url.rstrip('/') + '/feed/', home + 'feed/', home + 'rss.xml', home + 'en/rss.xml'):
        if u not in feed and len(feed) < 6:
            feed.append(u)
    migliore = None
    for u in feed:
        esito, vv = voci_feed(u)
        if esito != 'ok':
            continue
        recenti = [v for v in vv if v[0] and v[0] >= DAL.isoformat()]
        ultimo = max((v[0] for v in vv if v[0]), default='')
        if migliore is None or len(recenti) > len(migliore[2]):
            migliore = (u, vv, recenti, ultimo)
    if migliore and migliore[2]:
        return dict(r, esito='feed vivo', indirizzo=migliore[0], titoli=len(migliore[2]), con_data=len(migliore[2]),
                    ultimo=migliore[3], passi=' · '.join(passi)), [('feed',) + v for v in migliore[2]]
    if migliore:
        passi.append('feed fermo (ultimo: %s): %s' % (migliore[3] or 'senza data', migliore[0]))
    # 2. pagina
    if not testo:
        return dict(r, esito='non raggiungibile', indirizzo=url, titoli=0, con_data=0, ultimo='', passi=' · '.join(passi)), []
    tt = titoli_pagina(testo, url, solo_dopo)
    con_data = [t for t in tt if t[0]]
    tenuti = [t for t in tt if not t[0] or t[0] >= DAL.isoformat()]
    if not tt:
        esito = 'pagina senza titoli leggibili (forse fatta con JavaScript)'
    elif not con_data:
        esito = 'pagina letta, titoli senza data'
    else:
        esito = 'pagina letta'
    return dict(r, esito=esito, indirizzo=url, titoli=len(tenuti), con_data=len([t for t in tenuti if t[0]]),
                ultimo=max((t[0] for t in con_data), default=''), passi=' · '.join(passi)), [('pagina',) + t for t in tenuti]


def main():
    with open(os.path.join(base, 'fonti', 'aziende-novita.csv'), encoding='utf-8-sig', newline='') as f:
        elenco = list(csv.DictReader(f))
    with ThreadPoolExecutor(8) as ex:
        ris = list(ex.map(azienda, elenco))
    nome = os.path.join(base, 'dati', 'novita-aziende-%s.csv' % OGGI.isoformat())
    campi = ['azienda', 'sede', 'tipo', 'canale', 'data', 'titolo', 'pet', 'link']
    n = 0
    with open(nome, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for e, vv in ris:
            for canale, d, titolo, link in vv:
                w.writerow(dict(azienda=e['azienda'], sede=e['sede'], tipo=e['tipo'], canale=canale, data=d,
                                titolo=titolo, pet=int(pf.pet(titolo)), link=link))
                n += 1
    esiti = os.path.join(base, 'fonti', 'prova-novita-aziende.csv')
    campi_e = ['azienda', 'sede', 'tipo', 'esito', 'titoli', 'con_data', 'ultimo', 'indirizzo', 'passi']
    with open(esiti, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi_e, quoting=csv.QUOTE_ALL, extrasaction='ignore')
        w.writeheader()
        w.writerows(e for e, _ in ris)
    with open(nome, encoding='utf-8-sig', newline='') as f:
        righe = list(csv.DictReader(f))
    assert len(righe) == n, 'il file riletto ha %d righe, ne aspettavo %d' % (len(righe), n)
    print('file scritto e riletto: %s · %d titoli da %d aziende su %d' % (
        nome, n, sum(1 for e, vv in ris if vv), len(ris)))
    for e, vv in ris:
        print('  %-24s %-14s %-52s titoli %3d · con data %3d · ultimo %s' % (
            e['azienda'][:24], e['sede'][:14], e['esito'][:52], e['titoli'], e['con_data'], e['ultimo'] or '-'))


if __name__ == '__main__':
    main()
