# -*- coding: utf-8 -*-
"""La ricerca scientifica sul PET per la raccolta del mattino.

Uso da solo (per provarlo):  python script/ricerca_scienza.py . [giorni]   stampa esiti e titoli in JSON
Dalla raccolta:              tutto(giorni, oggi) -> (righe, esiti)

Legge gli articoli e i preprint nuovi da Europe PMC (risponde senza chiave), i feed di alcune riviste
e la ricerca di Phys.org. Tiene solo i titoli che parlano di PET e di uno dei fili seguiti dal sito
(enzimi, riciclo chimico, riciclo meccanico, bottiglia e preforma, contatto con alimenti, concorrenti da piante)
e scarta il rumore (microplastiche, tessuti, asfalto, stampa 3D, usi medici).
Prove del 14 dicembre 2026: OpenAlex senza chiave dà 429, Crossref non ha i riassunti, arXiv non ha niente;
i feed di ACS, ChemRxiv, Nature (ricerca) ed EurekAlert respingono; quelli di Elsevier non hanno le date.
Solo libreria standard.
"""
import datetime as dt, html, json, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
PET = re.compile(r'polyethylene[ -]terephthalate|poly\(ethylene terephthalate\)|\bPET\b|\br-?PET\b|PETase|\bBHET\b|'
                 r'terephthalic acid|polyethylene furanoate|poly\(ethylene furanoate\)|\bPEF\b|furandicarboxylic', re.I)
FILI = re.compile(r'PETase|hydrolase|cutinase|enzym|depolymeri[sz]|glycolysis|methanolysis|hydrolysis|aminolysis|alcoholysis|'
                  r'post.?consumer|chemical(ly)? recycl|mechanical(ly)? recycl|recycled PET|\br-?PET\b|recycl|upcycl|bottle|preform|'
                  r'stretch[- ]blow|blow mou?lding|injection mou?lding|solid[- ]state poly|chain extend|decontaminat|'
                  r'food[- ]contact|migration|acetaldehyde|antimony|\bNIAS\b|non-intentionally|barrier|oxygen scavenger|'
                  r'intrinsic viscosity|crystalli[sz]ation|nucleating|furanoate|bio-?based|\bBHET\b|terephthalic acid|catalyst', re.I)
RUMORE = re.compile(r'micro[- ]?plastic|nano[- ]?plastic|\bPETG\b|asphalt|bitumen|concrete|mortar|cement|\bsoils?\b|pavement|'
                    r'fabric|textile|\bfib(er|re)s?\b|nanofib|\byarn|filament|nonwoven|scaffold|graft|suture|\bpatch|'
                    r'surgical|implant|membrane|electrode|sensor|batter(y|ies)|triboelectric|solar cell|photovoltaic|'
                    r'positron|tomograph|\bPET[/-]CT\b|\bPET[/-]MR|radiotracer|geotextile|3D.print|additive manufactur|'
                    r'flame[- ]retard|aerogel|\bfoam|track[- ]etched|\bdye(ing)?\b|coating for|wastewater treatment|adsorbent', re.I)

FEED = (   # riviste con un feed vivo e con le date (prova del 14 dicembre 2026)
    ('Polymers', 'https://www.mdpi.com/rss/journal/polymers'),
    ('Recycling', 'https://www.mdpi.com/rss/journal/recycling'),
    ('Packaging Technology and Science', 'https://onlinelibrary.wiley.com/feed/10991522/most-recent'),
    ('Journal of Applied Polymer Science', 'https://onlinelibrary.wiley.com/feed/10974628/most-recent'),
    ('Polymer Engineering and Science', 'https://onlinelibrary.wiley.com/feed/15482634/most-recent'),
    ('Phys.org', 'https://phys.org/rss-feed/search/?search=polyethylene+terephthalate'),
)
MESI = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}


def leggi(url, attesa=40):
    try:
        r = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': '*/*'})
        with urllib.request.urlopen(r, timeout=attesa) as f:
            return f.read(), ''
    except Exception as e:
        return b'', '%s: %s' % (type(e).__name__, str(e)[:120])


def pulito(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', html.unescape(s or '')))).strip()


def utile(titolo, resto=''):
    """Il titolo parla di PET (o lo dice il riassunto) e di uno dei fili, e non è rumore."""
    return bool(PET.search(titolo + ' ' + resto)) and bool(FILI.search(titolo)) and not RUMORE.search(titolo)


def giorno(s):
    """La data di una voce di feed: 2026-12-07… oppure Mon, 07 Dec 2026…"""
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)', s.strip())
    if m:
        return dt.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r'(\d{1,2}) ([A-Za-z]{3})[a-z]* (\d{4})', s)
    if m and m.group(2).lower() in MESI:
        return dt.date(int(m.group(3)), MESI[m.group(2).lower()], int(m.group(1)))
    return None


def riga(origine, fonte, data, titolo, sommario, link):
    h = urllib.parse.urlparse(link).netloc.lower()
    return dict(canale='scienza', origine=origine, nazione='', tema='ricerca', fonte_dominio=h[4:] if h.startswith('www.') else h,
                fonte_nome=fonte, data=data, titolo=titolo, sommario=sommario[:300], link=link)


def europepmc(dal, oggi):
    righe, visti = [], 0
    for extra in ('NOT SRC:PPR', 'AND SRC:PPR'):          # articoli, poi preprint
        q = ('(TITLE:"polyethylene terephthalate" OR ABSTRACT:"polyethylene terephthalate" OR TITLE:PETase) '
             'AND FIRST_PDATE:[%s TO %s] %s' % (dal, oggi, extra))
        b, err = leggi('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%s&format=json&pageSize=100&resultType=core&sort=%s'
                       % (urllib.parse.quote(q, safe=''), urllib.parse.quote('P_PDATE_D desc', safe='')))
        if err:
            return righe, err
        for r in json.loads(b).get('resultList', {}).get('result', []):
            visti += 1
            t, riass = pulito(r.get('title')).rstrip('.'), pulito(r.get('abstractText'))
            d = r.get('firstPublicationDate') or ''
            link = 'https://doi.org/' + r['doi'] if r.get('doi') else 'https://europepmc.org/article/%s/%s' % (r.get('source'), r.get('id'))
            rivista = ((r.get('journalInfo') or {}).get('journal') or {}).get('title') or \
                      (r.get('bookOrReportDetails') or {}).get('publisher') or 'Europe PMC'
            if t and d and utile(t, riass):
                righe.append(riga('Europe PMC', rivista + (' (preprint)' if 'SRC:PPR' in extra and 'AND' in extra else ''), d, t, riass, link))
    return righe, 'ok, %d letti' % visti


def feed(nome, url, dal, oggi):
    b, err = leggi(url)
    if err:
        return [], err
    try:
        root = ET.fromstring(b)
    except ET.ParseError:
        return [], 'non è un feed'
    tag = lambda e: e.tag.split('}')[-1].lower()
    righe, visti = [], 0
    for it in (e for e in root.iter() if tag(e) in ('item', 'entry')):
        c = {}
        for x in it:
            c.setdefault(tag(x), x)
        visti += 1
        t = pulito(''.join(c['title'].itertext()) if 'title' in c else '')
        somm = pulito(' '.join(''.join(c[k].itertext()) for k in ('description', 'summary') if k in c))
        link = (c['link'].text or '').strip() or c['link'].get('href', '') if 'link' in c else ''
        d = None
        for k in ('date', 'pubdate', 'published', 'updated'):
            if k in c and c[k].text:
                d = giorno(c[k].text)
                if d:
                    break
        if not (t and link and d and dal <= d <= oggi + dt.timedelta(days=1)):
            continue
        if utile(t, somm if nome == 'Phys.org' else ''):
            righe.append(riga(nome, nome, min(d, oggi).isoformat(), t, somm, link.split('?af=')[0]))
    return righe, 'ok, %d letti' % visti


def tutto(giorni, oggi):
    dal = oggi - dt.timedelta(days=giorni)
    righe, esiti = [], {}
    try:
        r, esiti['Europe PMC'] = europepmc(dal, oggi)
        righe += r
    except Exception as e:
        esiti['Europe PMC'] = '%s: %s' % (type(e).__name__, str(e)[:120])
    for nome, url in FEED:
        try:
            r, esiti[nome] = feed(nome, url, dal, oggi)
            righe += r
        except Exception as e:
            esiti[nome] = '%s: %s' % (type(e).__name__, str(e)[:120])
    esiti['titoli tenuti'] = len(righe)
    return righe, esiti


if __name__ == '__main__':
    g = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    rr, ee = tutto(g, dt.date.today())
    print(json.dumps({'esiti': ee, 'righe': rr}, ensure_ascii=False, indent=1))
