# -*- coding: utf-8 -*-
"""Costruisce il sito in docs/index.html.

Uso:  py -3 script/costruisci_sito.py . [AAAA-MM-GG]

Legge:
  dati/notizie.json          le notizie (titolo e riga in italiano, fonti con link)
  dati/numeri.json           il numero del giorno
  dati/prezzi-mondo.json     i prezzi mensili degli altri mercati (facoltativo)
  dati/prezzo-europa.json    il valore medio in dogana del PET importato nella UE (facoltativo)
  dati/link-originali.json   (se c'è) indirizzo della fonte al posto del link di Google News
  fonti/registro-fonti.csv   il registro delle fonti
  sito/pagine-fisse.json     i testi delle pagine fisse
  sito/ricerca-anni.tsv      la cronologia della ricerca (pagina «La ricerca anno per anno»)
  sito/fiere.tsv             il calendario di fiere e convegni (pagina «Fiere e convegni»)
  sito/modello.html          la grafica
Scrive docs/index.html (una sola pagina con i dati dentro) e docs/.nojekyll, poi rilegge quello che ha scritto.
Solo libreria standard.
"""
import csv, datetime, json, os, re, sys

TEMI = {
    'fab': {'nome': 'Fabbriche e aziende', 'breve': 'Fabbriche e aziende',
            'dentro': 'impianti nuovi e chiusi, acquisizioni, conti, vertenze e incidenti', 'sezioni': [2, 17, 19]},
    'mer': {'nome': 'Mercato: prezzi, materie prime, dazi', 'breve': 'Mercato e dazi',
            'dentro': 'prezzi di PET e riciclato, paraxilene, PTA, MEG, salvaguardie e antidumping', 'sezioni': [7, 8, 9]},
    'ric': {'nome': 'Riciclo e cauzione', 'breve': 'Riciclo e cauzione',
            'dentro': 'riciclo meccanico e chimico, raccolta, deposito cauzionale', 'sezioni': [3, 13]},
    'tec': {'nome': 'Macchine e tecnologia', 'breve': 'Macchine e tecnologia',
            'dentro': 'presse, soffiatrici, stampi, alleggerimento, colli e tappi', 'sezioni': [4, 5, 6, 18]},
    'nor': {'nome': 'Norme e leggi', 'breve': 'Norme e leggi',
            'dentro': 'regolamento imballaggi, plastica monouso, plastic tax, granuli', 'sezioni': [10]},
    'cli': {'nome': 'Clienti, consumi e concorrenti', 'breve': 'Clienti e concorrenti',
            'dentro': 'marchi di acqua e bibite, tasse sulle bibite, lattina, vetro, carta, PEF', 'sezioni': [11, 12, 16]},
    # dal 17 dicembre 2026 «Salute e opinione» (sal) è dentro la ricerca (scelta del committente: ricerca per prima)
    'sci': {'nome': 'Ricerca, salute e opinione pubblica', 'breve': 'Ricerca e salute',
            'dentro': 'studi e risultati di laboratorio (enzimi, riciclo chimico, materiali nuovi), poi richiami, microplastiche, associazioni ambientaliste', 'sezioni': [6, 14, 15]},
}
TIPI_RICERCA = {'lab': 'Laboratorio', 'fab': 'Fabbrica', 'reg': 'Regole'}
LETTA_RICERCA = '2026-12-14'     # giorno in cui le fonti di sito/ricerca-anni.tsv sono state lette
AREE = ('eu', 'asia', 'nam', 'lat', 'mea', 'mondo')   # Europa, Asia e Oceania, Nord America, America Latina, Medio Oriente e Africa, più paesi
ACCESSO = (('parziale', 'in parte a pagamento'), ('pagamento', 'in parte a pagamento'),
           ('anti-robot', 'chiede una verifica'))
# pezzi di nota che parlano di come è fatto il registro, non della fonte (regola 4 di CLAUDE.md)
INTERNO = re.compile(r'giudizi:|feed|script|\bR\d\d\b|RAP |rapporto|riprova|registro|fase [A-E]\b|candidat|interroga|indirizz|'
                     r'grezzo|pagina fissa|ricontrollare|non misurata|falso amico|filtro|mai cercare|^come |elenco vuoto|'
                     r'nessun titolo|lenta|20\d\d|in contrasto|google news|^resta ', re.I)


def leggi_json(percorso, vuoto=None):
    if not os.path.exists(percorso):
        return vuoto
    with open(percorso, encoding='utf-8') as f:
        return json.load(f)


def leggi_anni(base):
    """La cronologia della ricerca: sito/ricerca-anni.tsv, una voce per riga (anno, tipo, testo, fonte, indirizzo
    e, se diverso da LETTA_RICERCA, il giorno di lettura). Ogni voce deve avere la sua fonte."""
    percorso = os.path.join(base, 'sito', 'ricerca-anni.tsv')
    if not os.path.exists(percorso):
        return []
    anni = {}
    with open(percorso, encoding='utf-8') as f:
        for i, riga in enumerate(f, 1):
            if not riga.strip():
                continue
            c = riga.rstrip('\n').split('\t')
            assert len(c) in (5, 6), 'ricerca-anni.tsv riga %d: %d colonne' % (i, len(c))
            anno, tipo, testo, fonte, url = c[:5]
            assert re.fullmatch(r'(19|20)\d\d', anno) and tipo in TIPI_RICERCA, 'ricerca-anni.tsv riga %d: anno o tipo' % i
            assert testo and fonte and url.startswith('http'), 'ricerca-anni.tsv riga %d: voce senza fonte' % i
            anni.setdefault(anno, []).append({'k': tipo, 't': testo, 'f': fonte, 'u': url,
                                              'l': c[5] if len(c) == 6 and c[5] else LETTA_RICERCA})
    ordine = {'lab': 0, 'fab': 1, 'reg': 2}
    return [{'anno': a, 'voci': sorted(v, key=lambda x: ordine[x['k']])} for a, v in sorted(anni.items(), reverse=True)]


TIPI_EVENTO = ('fiera', 'convegno')


def leggi_fiere(base):
    """Il calendario: sito/fiere.tsv, prima riga intestazione, colonne inizio, fine, nome, tipo, luogo, paese, area,
    cosa, indirizzo, letto. Ogni evento ha il sito ufficiale e il giorno in cui le date sono state lette lì.
    Inizio e fine vuoti = edizione nuova non ancora annunciata (la riga «cosa» dice quando è stata l'ultima)."""
    percorso = os.path.join(base, 'sito', 'fiere.tsv')
    if not os.path.exists(percorso):
        return []
    eventi = []
    with open(percorso, encoding='utf-8') as f:
        for i, riga in enumerate(f, 1):
            if i == 1 or not riga.strip():
                continue
            c = riga.rstrip('\n').split('\t')
            assert len(c) == 10, 'fiere.tsv riga %d: %d colonne' % (i, len(c))
            inizio, fine, nome, tipo, luogo, paese, area, cosa, url, letto = c
            assert tipo in TIPI_EVENTO and area in AREE, 'fiere.tsv riga %d: tipo o area' % i
            assert nome and luogo and cosa and url.startswith('http'), 'fiere.tsv riga %d: voce senza sito ufficiale' % i
            datetime.date.fromisoformat(letto)
            assert bool(inizio) == bool(fine), 'fiere.tsv riga %d: inizio e fine vanno insieme' % i
            if inizio:
                assert datetime.date.fromisoformat(inizio) <= datetime.date.fromisoformat(fine), 'fiere.tsv riga %d: date' % i
            eventi.append({'i': inizio, 'f': fine, 'n': nome, 'k': tipo, 'l': luogo, 'p': paese, 'a': area,
                           't': cosa, 'u': url, 'v': letto})
    eventi.sort(key=lambda x: (x['i'] or '9999', x['n']))
    return eventi


def nota_pulita(nota):
    pezzi = []
    for p in re.split(r' \| |; ', nota):
        p = re.sub(r'^controllo:\s*', '', p.strip())
        if p and not INTERNO.search(p):
            pezzi.append(p[0].upper() + p[1:])
    return '. '.join(pezzi)


def leggi_fonti(base):
    fonti, sezioni = [], {}
    with open(os.path.join(base, 'fonti', 'registro-fonti.csv'), encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):
            m = re.match(r'(\d+)\s+(.*)', r['sezione'])
            if not m:
                continue
            s = int(m.group(1))
            if r['ruolo'] not in ('fonte-notizie', 'fonte-riferimento') or s == 0 or not r['url_principale']:
                continue
            sezioni[s] = m.group(2)
            accesso = ''
            for chiave, testo in ACCESSO:
                if chiave in r['accesso']:
                    accesso = testo
                    break
            fonti.append({'d': r['dominio'], 'u': r['url_principale'], 'r': 'n' if r['ruolo'] == 'fonte-notizie' else 'r',
                          'g': r['giudizio'], 's': s, 'a': r['area'], 'l': r['lingua'], 'x': accesso,
                          'n': nota_pulita(r['note'])})
    return fonti, {str(k): sezioni[k] for k in sorted(sezioni)}


def controlla_notizie(notizie):
    visti = set()
    for n in notizie:
        for campo in ('id', 'data', 'tema', 'area', 'titolo', 'riga', 'fonti'):
            assert n.get(campo), 'notizia senza %s: %r' % (campo, n.get('id'))
        assert n['id'] not in visti, 'id doppio: ' + n['id']
        visti.add(n['id'])
        assert n['tema'] in TEMI, 'tema sconosciuto in ' + n['id']
        assert n['area'] in AREE, 'area sconosciuta in ' + n['id']
        n.setdefault('paese', '')
        datetime.date.fromisoformat(n['data'])
        for f in n['fonti']:
            assert f.get('nome') and f.get('url', '').startswith('http'), 'fonte incompleta in ' + n['id']


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else '.'
    oggi = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
    datetime.date.fromisoformat(oggi)

    notizie = leggi_json(os.path.join(base, 'dati', 'notizie.json'))
    controlla_notizie(notizie)
    numeri = leggi_json(os.path.join(base, 'dati', 'numeri.json'), [])
    prezzi = leggi_json(os.path.join(base, 'dati', 'prezzi-mondo.json'), None)
    dogana = leggi_json(os.path.join(base, 'dati', 'prezzo-europa.json'), None)
    originali = leggi_json(os.path.join(base, 'dati', 'link-originali.json'), {})
    da_google = risolti = 0
    for voce in [f for n in notizie for f in n['fonti']] + numeri:
        if 'news.google.com' in voce['url']:
            da_google += 1
            if originali.get(voce['url']):
                voce['url'] = originali[voce['url']]
                risolti += 1
    notizie = [n for n in notizie if n['data'] <= oggi]
    notizie.sort(key=lambda n: (n['data'], len(n['fonti'])), reverse=True)

    fonti, sezioni = leggi_fonti(base)
    pagine = leggi_json(os.path.join(base, 'sito', 'pagine-fisse.json'))['pagine']
    for p in pagine:
        for s in p['sezioni']:
            assert str(s) in sezioni, 'pagina %s: sezione %s non è nel registro' % (p['id'], s)
        for fatto in p.get('fatti', []):
            assert fatto['url'].startswith('http') and fatto['letto'], 'fatto senza fonte in ' + p['id']
        if p['id'] == 'ricerca':
            anni = leggi_anni(base)
            if anni:
                p['anni'] = anni
        if p['id'] == 'fiere':
            eventi = leggi_fiere(base)
            if eventi:
                p['eventi'] = eventi

    dati = {'oggi': oggi, 'temi': {k: {c: v[c] for c in ('nome', 'breve', 'dentro')} for k, v in TEMI.items()},
            'notizie': notizie, 'numeri': numeri, 'prezzi': prezzi, 'dogana': dogana, 'pagine': pagine, 'fonti': fonti,
            'sezioni': sezioni}
    with open(os.path.join(base, 'sito', 'modello.html'), encoding='utf-8') as f:
        modello = f.read()
    assert modello.count('__DATI__') == 1, 'il modello deve avere un solo segnaposto __DATI__'
    blocco = json.dumps(dati, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    pagina = modello.replace('__DATI__', blocco)

    os.makedirs(os.path.join(base, 'docs'), exist_ok=True)
    uscita = os.path.join(base, 'docs', 'index.html')
    with open(uscita, 'w', encoding='utf-8', newline='\n') as f:
        f.write(pagina)
    with open(os.path.join(base, 'docs', '.nojekyll'), 'w', encoding='utf-8') as f:
        f.write('')

    # rilettura: il file scritto deve contenere gli stessi dati
    with open(uscita, encoding='utf-8') as f:
        riletto = f.read()
    m = re.search(r'<script id="dati" type="application/json">(.*?)</script>', riletto, re.S)
    assert m, 'blocco dei dati non trovato nel file scritto'
    r = json.loads(m.group(1))
    assert len(r['notizie']) == len(notizie) and len(r['fonti']) == len(fonti) and len(r['pagine']) == len(pagine)
    settimana = sum(1 for n in notizie if (datetime.date.fromisoformat(oggi) - datetime.date.fromisoformat(n['data'])).days < 7)
    print('sito scritto e riletto: %s (%d KB)' % (uscita, len(riletto.encode('utf-8')) // 1024))
    print('  giorno %s · %d notizie (%d della settimana, %d in archivio) · %d articoli' % (
        oggi, len(notizie), settimana, len(notizie) - settimana, sum(len(n['fonti']) for n in notizie)))
    print('  %d fonti · %d pagine fisse · %d numeri' % (len(fonti), len(pagine), len(numeri)))
    print('  link di Google News: %d, di cui %d sostituiti con la fonte originale' % (da_google, risolti))


if __name__ == '__main__':
    main()
