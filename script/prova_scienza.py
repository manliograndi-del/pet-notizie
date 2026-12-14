# -*- coding: utf-8 -*-
"""Prova delle fonti di ricerca scientifica sul PET (14 dicembre 2026).

Uso:  python script/prova_scienza.py . [giorni]
Interroga archivi di articoli, preprint, brevetti e feed di riviste, e conta che cosa danno
sugli ultimi giorni. Scrive dati/prova-scienza.json e lo rilegge. Solo libreria standard.
"""
import datetime as dt, json, os, re, sys, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

base = sys.argv[1] if len(sys.argv) > 1 else '.'
GIORNI = int(sys.argv[2]) if len(sys.argv) > 2 else 91
OGGI = dt.date.today()
DAL = OGGI - dt.timedelta(days=GIORNI)
UA = 'pet-notizie-prova/1.0 (lettore di titoli; python-urllib)'
UAB = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
PET = re.compile(r'polyethylene[ -]terephthalate|poly\(ethylene terephthalate\)|\bPET\b|\brPET\b|PETase|terephthal|preform|polyester bottle', re.I)


def leggi(url, ua=UA, attesa=40):
    try:
        r = urllib.request.Request(url, headers={'User-Agent': ua, 'Accept': '*/*'})
        with urllib.request.urlopen(r, timeout=attesa) as f:
            return f.status, f.read(), ''
    except Exception as e:
        return getattr(e, 'code', 0), b'', '%s: %s' % (type(e).__name__, str(e)[:150])


def q(s):
    return urllib.parse.quote(s, safe='')


P = '("polyethylene terephthalate" OR "poly(ethylene terephthalate)")'
TEMI = {
    'tutto': P,
    'riciclo chimico': P + ' AND (glycolysis OR methanolysis OR hydrolysis OR depolymerization OR depolymerisation OR "chemical recycling" OR aminolysis)',
    'enzimi': P + ' AND (PETase OR cutinase OR enzymatic OR enzyme OR biodegradation)',
    'riciclo meccanico e rPET': P + ' AND ("mechanical recycling" OR "recycled PET" OR rPET OR "bottle-to-bottle" OR "solid state polycondensation" OR "chain extender" OR decontamination)',
    'bottiglie e preforme': P + ' AND (preform OR "stretch blow" OR "blow molding" OR "blow moulding" OR "injection molding" OR bottle)',
    'contatto con alimenti': P + ' AND (migration OR "food contact" OR acetaldehyde OR antimony OR "non-intentionally added" OR NIAS)',
    'barriera e proprieta': P + ' AND (barrier OR permeability OR crystallization OR crystallisation OR "intrinsic viscosity" OR "oxygen scavenger")',
    'concorrenti (PEF, bio-PET)': '"polyethylene furanoate" OR "poly(ethylene furanoate)" OR "bio-based PET" OR "furandicarboxylic acid"',
}
esito = {'giorno': str(OGGI), 'dal': str(DAL), 'fonti': {}}


def prova(nome, f):
    try:
        esito['fonti'][nome] = f()
    except Exception as x:
        esito['fonti'][nome] = {'errore': '%s: %s' % (type(x).__name__, str(x)[:200])}


def openalex():
    oa = {}
    for nome, t in TEMI.items():
        f = 'title_and_abstract.search:%s,from_publication_date:%s' % (t, DAL)
        c, b, e = leggi('https://api.openalex.org/works?filter=%s&per_page=25&sort=publication_date:desc' % q(f))
        if e or c != 200:
            oa[nome] = {'errore': e or c}
            continue
        j = json.loads(b)
        oa[nome] = {'conta': j['meta']['count'], 'esempi': [
            {'t': (w.get('title') or '')[:160], 'd': w.get('publication_date'), 'tipo': w.get('type'),
             'riv': ((w.get('primary_location') or {}).get('source') or {}).get('display_name'),
             'doi': w.get('doi'), 'riassunto': bool(w.get('abstract_inverted_index')),
             'paesi': sorted({i.get('country_code') for a in w.get('authorships', []) for i in a.get('institutions', []) if i.get('country_code')})}
            for w in j['results'][:12]]}
        time.sleep(0.3)
    for chiave, gb in (('riviste', 'primary_location.source.id'), ('tipi', 'type'), ('paesi', 'authorships.institutions.country_code')):
        f = 'title_and_abstract.search:%s,from_publication_date:%s' % (TEMI['tutto'], DAL)
        c, b, e = leggi('https://api.openalex.org/works?filter=%s&group_by=%s' % (q(f), gb))
        oa[chiave] = e or [(g['key_display_name'], g['count']) for g in json.loads(b)['group_by'][:40]]
    f = 'title_and_abstract.search:%s,from_publication_date:%s' % (TEMI['tutto'], OGGI - dt.timedelta(days=7))
    c, b, e = leggi('https://api.openalex.org/works?filter=%s&per_page=1' % q(f))
    oa['ultimi 7 giorni'] = e or json.loads(b)['meta']['count']
    return oa


def crossref():
    cr = {}
    for nome, par in (('articoli', 'type:journal-article'), ('preprint', 'type:posted-content')):
        u = ('https://api.crossref.org/works?query.bibliographic=%s&filter=from-pub-date:%s,%s&rows=100&sort=published&order=desc'
             '&select=DOI,title,container-title,published,abstract,publisher' % (q('polyethylene terephthalate'), DAL, par))
        c, b, e = leggi(u)
        if e or c != 200:
            cr[nome] = {'errore': e or c}
            continue
        m = json.loads(b)['message']
        veri = [i for i in m['items'] if PET.search(' '.join(i.get('title') or []))]
        cr[nome] = {'totale dichiarato': m['total-results'], 'letti': len(m['items']), 'con PET nel titolo': len(veri),
                    'con riassunto': sum(1 for i in veri if i.get('abstract')),
                    'esempi': [{'t': ' '.join(i.get('title') or [])[:160], 'riv': ' '.join(i.get('container-title') or []) or i.get('publisher'),
                                'd': '-'.join(str(x) for x in (i.get('published') or {}).get('date-parts', [[]])[0]), 'doi': i['DOI']} for i in veri[:12]]}
    u = ('https://api.crossref.org/works?query.bibliographic=%s&filter=from-pub-date:%s,container-title:EFSA+Journal&rows=40&select=DOI,title,published'
         % (q('recycle post-consumer PET food contact'), DAL))
    c, b, e = leggi(u)
    cr['EFSA Journal'] = e or [(' '.join(i.get('title') or [])[:170], i['DOI']) for i in json.loads(b)['message']['items'] if PET.search(' '.join(i.get('title') or []))]
    return cr


def europepmc():
    ep = {}
    for nome, extra in (('articoli', 'NOT SRC:PPR'), ('preprint', 'AND SRC:PPR')):
        qq = '(TITLE:"polyethylene terephthalate" OR ABSTRACT:"polyethylene terephthalate" OR TITLE:PETase) AND FIRST_PDATE:[%s TO %s] %s' % (DAL, OGGI, extra)
        c, b, e = leggi('https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%s&format=json&pageSize=25&resultType=lite&sort=%s' % (q(qq), q('P_PDATE_D desc')))
        if e or c != 200:
            ep[nome] = {'errore': e or c}
            continue
        j = json.loads(b)
        ep[nome] = {'conta': j.get('hitCount'), 'esempi': [{'t': r.get('title', '')[:160], 'riv': r.get('journalTitle') or (r.get('bookOrReportDetails') or {}).get('publisher'), 'd': r.get('firstPublicationDate'), 'doi': r.get('doi')} for r in j.get('resultList', {}).get('result', [])[:12]]}
    return ep


def arxiv():
    c, b, e = leggi('https://export.arxiv.org/api/query?search_query=%s&sortBy=submittedDate&sortOrder=descending&max_results=100' % q('abs:"polyethylene terephthalate" OR ti:PETase'))
    if e:
        return {'errore': e}
    ns = {'a': 'http://www.w3.org/2005/Atom'}
    v = [(x.findtext('a:published', '', ns)[:10], ' '.join(x.findtext('a:title', '', ns).split())[:160]) for x in ET.fromstring(b).findall('a:entry', ns)]
    v = [x for x in v if x[0] >= str(DAL)]
    return {'conta': len(v), 'esempi': v[:10]}


prova('Crossref', crossref)
prova('Europe PMC', europepmc)
prova('arXiv', arxiv)


def feed(url, ua=UAB):
    c, b, e = leggi(url, ua)
    if e or c != 200:
        return {'errore': e or c}
    try:
        root = ET.fromstring(b)
    except ET.ParseError as x:
        return {'errore': 'non è un feed (%s), %d byte, inizio: %s' % (x, len(b), b[:80].decode('utf-8', 'replace'))}
    tag = lambda el: el.tag.split('}')[-1].lower()
    tit = []
    for it in (el for el in root.iter() if tag(el) in ('item', 'entry')):
        d = {tag(c2): (c2.text or '') for c2 in it}
        link = d.get('link', '').strip()
        if not link:
            for c2 in it:
                if tag(c2) == 'link' and c2.get('href'):
                    link = c2.get('href')
                    break
        tit.append((' '.join(d.get('title', '').split())[:200], (d.get('pubdate') or d.get('date') or d.get('updated') or d.get('published') or '')[:25],
                    PET.search(d.get('title', '') + ' ' + d.get('description', '') + ' ' + d.get('summary', '')) is not None, link))
    return {'voci': len(tit), 'con PET': sum(1 for t in tit if t[2]), 'esempi PET': [(t[0], t[1], t[3]) for t in tit if t[2]][:15],
            'tutte': [(t[0], t[1], t[3]) for t in tit][:25] if 'news.google' in url or 'phys.org/rss-feed/search' in url else []}


gn = lambda s: 'https://news.google.com/rss/search?q=%s&hl=en-US&gl=US&ceid=US:en' % q(s + ' when:90d')
FEED = {
    'riviste': {
        'Polymers (MDPI)': 'https://www.mdpi.com/rss/journal/polymers',
        'Recycling (MDPI)': 'https://www.mdpi.com/rss/journal/recycling',
        'Polymer Degradation and Stability': 'https://rss.sciencedirect.com/publication/science/01413910',
        'Waste Management': 'https://rss.sciencedirect.com/publication/science/0956053X',
        'Resources, Conservation and Recycling': 'https://rss.sciencedirect.com/publication/science/09213449',
        'Food Packaging and Shelf Life': 'https://rss.sciencedirect.com/publication/science/22142894',
        'Polymer (Elsevier)': 'https://rss.sciencedirect.com/publication/science/00323861',
        'Packaging Technology and Science': 'https://onlinelibrary.wiley.com/feed/10991522/most-recent',
        'Journal of Applied Polymer Science': 'https://onlinelibrary.wiley.com/feed/10974628/most-recent',
        'Polymer Engineering and Science': 'https://onlinelibrary.wiley.com/feed/15482634/most-recent',
        'EFSA Journal': 'https://efsa.onlinelibrary.wiley.com/feed/18314732/most-recent',
        'ACS Sustainable Chemistry and Engineering': 'https://pubs.acs.org/action/showFeed?type=axatoc&feed=rss&jc=ascecg',
        'Green Chemistry (RSC)': 'http://feeds.rsc.org/rss/gc',
        'Food Additives and Contaminants A': 'https://www.tandfonline.com/feed/rss/tfac20',
        'Nature (cerca)': 'https://www.nature.com/search.rss?q=%22polyethylene%20terephthalate%22&order=date_desc',
        'ChemRxiv (cerca)': 'https://chemrxiv.org/engage/rss/chemrxiv?text=polyethylene%20terephthalate',
    },
    'notizie di scienza': {
        'Phys.org (cerca)': 'https://phys.org/rss-feed/search/?search=polyethylene+terephthalate',
        'Phys.org polimeri': 'https://phys.org/rss-feed/chemistry-news/polymers/',
        'EurekAlert chimica': 'https://www.eurekalert.org/rss/chemistry_physics_matsci.xml',
        'ScienceDaily riciclo': 'https://www.sciencedaily.com/rss/earth_climate/recycling_and_waste.xml',
        'Chemistry World': 'https://www.chemistryworld.com/rss',
        'C&EN': 'https://cen.acs.org/content/cen/feeds/rss/latestnews.xml',
        'GN: PETase / enzyme': gn('PETase OR "PET-degrading enzyme" OR "plastic-eating enzyme"'),
        'GN: researchers PET': gn('"polyethylene terephthalate" (researchers OR study OR university OR scientists)'),
        'GN: PET chemical recycling study': gn('PET plastic (depolymerization OR glycolysis OR methanolysis) (study OR researchers)'),
        'GN: PET bottle study': gn('"PET bottles" (study OR researchers) (microplastics OR antimony OR migration)'),
        'GN: siti di scienza': gn('"polyethylene terephthalate" (site:phys.org OR site:eurekalert.org OR site:sciencedaily.com OR site:techxplore.com)'),
        'GN: istituti': gn('PET (recycling OR bottle OR preform) (Fraunhofer OR NREL OR "Oak Ridge" OR CSIRO OR KAIST OR "Chinese Academy of Sciences")'),
        'GN: preforme e soffiaggio': gn('("PET preform" OR "preform" OR "stretch blow molding") (Husky OR Sidel OR Krones OR KHS OR SIPA OR Sacmi OR Netstal OR "Nissei ASB") (new OR launches OR technology)'),
        'GN: riciclo in impianto': gn('(rPET OR "recycled PET") ("bottle-to-bottle" OR "food-grade" OR decontamination OR Starlinger OR Erema OR "solid state") (plant OR line OR technology)'),
        'GN: riciclo chimico in impianto': gn('PET ("chemical recycling" OR "enzymatic recycling" OR depolymerization) (Carbios OR Eastman OR Loop OR JEPLAN OR revalyu OR gr3n OR Indorama) (plant OR pilot OR demonstration)'),
        'GN: brevetti': gn('(patent OR patented) (PET OR rPET) (preform OR bottle OR recycling) (Husky OR Sidel OR Krones OR KHS OR SIPA OR Sacmi OR Carbios OR Eastman OR Indorama OR Alpla)'),
        'GN: fabbrica': gn('("PET preform" OR "PET bottle" OR "stretch blow") (lightweighting OR "new technology" OR "cycle time" OR "energy saving" OR "tethered")'),
    },
    'brevetti': {
        'Patentscope RSS': 'https://patentscope.wipo.int/search/rss?query=' + q('EN_TI:("polyethylene terephthalate" OR preform)') + '&office=&sortOption=Pub+Date+Desc',
        'Google Patents (xhr)': 'https://patents.google.com/xhr/query?url=' + q('q=("polyethylene terephthalate")+(preform+OR+bottle+OR+recycling)&after=publication:%s&sort=new' % DAL.strftime('%Y%m%d')) + '&exp=',
        'Espacenet RSS': 'https://worldwide.espacenet.com/websyndication/searchFeed?DB=EPODOC&ST=advanced&TI=' + q('polyethylene terephthalate') + '&locale=en_EP',
        'GN: patent PET': gn('patent ("PET preform" OR "PET bottle" OR "PET recycling") (granted OR filed OR application)'),
    },
}


def xhr(u):
    c, b, e = leggi(u, UAB)
    if e:
        return {'errore': e}
    j = json.loads(b)
    ris = [r['patent'] for cl in j['results']['cluster'] for r in cl['result']]
    return {'totale': j['results'].get('total_num_results'), 'esempi': [(re.sub('<[^>]+>', '', r.get('title', ''))[:150], r.get('publication_number'), r.get('publication_date'), r.get('assignee')) for r in ris[:10]]}


for gruppo, d in FEED.items():
    for nome, u in d.items():
        prova(gruppo + ' / ' + nome, (lambda u=u: xhr(u)) if 'xhr/query' in u else (lambda u=u: feed(u)))
        time.sleep(0.5)

os.makedirs(os.path.join(base, 'dati'), exist_ok=True)
p = os.path.join(base, 'dati', 'prova-scienza.json')
with open(p, 'w', encoding='utf-8') as f:
    json.dump(esito, f, ensure_ascii=False, indent=1)
with open(p, encoding='utf-8') as f:
    json.load(f)
print('scritto', p, os.path.getsize(p), 'byte')
