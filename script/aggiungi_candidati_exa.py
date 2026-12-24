# -*- coding: utf-8 -*-
"""Aggiunge ai candidati del giorno i risultati delle ricerche Exa fatte da Claude nella routine del mattino.

Uso:  python script/aggiungi_candidati_exa.py . AAAA-MM-GG risultati.json [--prova] [--canale web]

Con --canale web (dal 25 dicembre 2026, finché mancano i crediti Exa) i risultati sono quelli delle stesse sei
ricerche fatte da Claude con la sua ricerca sul web: entrano con canale «web» ed esiti in «esiti.web», così si
contano a parte da quelli di Exa. Senza l'opzione il canale è «exa».

risultati.json (scritto da Claude con i risultati di web_search_exa, uno per articolo):
  {"ricerche": 6,
   "risultati": [{"ricerca": "prezzi", "titolo": "…", "fonte_nome": "ChemOrbis", "fonte_dominio": "chemorbis.com",
                  "data": "2026-12-10", "link": "https://…", "sommario": "due o tre frasi dall'estratto"}],
   "scartati_deboli": [{"fonte_dominio": "news.rezycology.com", "titolo": "…"}]}

Un risultato entra fra i candidati con canale «exa» solo se:
- il dominio non è nell'elenco dei siti scritti da un'AI (DEBOLI qui sotto: si scartano e si contano);
- la data c'è ed è degli ultimi 10 giorni (aggiungi_notizie.py non accetta notizie più vecchie);
- titolo e link non sono già visti (dati/visti.txt) e il link non è già una fonte di dati/notizie.json.
I candidati nuovi prendono i numeri «n» dopo quelli della raccolta, così le notizie li citano come gli altri.
Le impronte vanno in dati/visti.txt (domani non tornano) e gli esiti in «esiti.exa» del file dei candidati.
Rilanciarlo non raddoppia niente. Con --prova dice cosa farebbe e non scrive. Solo libreria standard.
"""
import datetime as dt, importlib.util, json, os, sys

base, GIORNO, FILE = sys.argv[1], sys.argv[2], sys.argv[3]
PROVA = '--prova' in sys.argv
CANALE = sys.argv[sys.argv.index('--canale') + 1] if '--canale' in sys.argv else 'exa'
assert CANALE in ('exa', 'web'), 'canale sconosciuto: ' + CANALE
G = dt.date.fromisoformat(GIORNO)

# Siti scritti interamente da un'AI o pagine generiche senza cifre verificabili (prova del 16 dicembre 2026).
DEBOLI = {'news.rezycology.com', 'rezycology.com', 'packagingnewsdaily.com', 'evidy.it', 'hcfoods.com',
          'polymersbazaar.com', 'finechem.net'}

_sp = importlib.util.spec_from_file_location('filtro', os.path.join(base, 'script', 'filtro.py'))
fl = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(fl)


def leggi(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def main():
    p_cand = os.path.join(base, 'dati', 'giorno', GIORNO + '-candidati.json')
    p_visti = os.path.join(base, 'dati', 'visti.txt')
    cand = leggi(p_cand) if os.path.exists(p_cand) else {
        'giorno': GIORNO, 'dal': GIORNO, 'raccolto_alle': '', 'esiti': {}, 'numeri': [], 'candidati': []}
    ingresso = leggi(FILE)
    visti = set()
    if os.path.exists(p_visti):
        with open(p_visti, encoding='utf-8') as f:
            visti = {r.split()[-1] for r in f if r.strip()}
    link_sito = {f['url'] for n in leggi(os.path.join(base, 'dati', 'notizie.json')) for f in n['fonti']}

    deboli = len(ingresso.get('scartati_deboli', []))
    vecchi = gia = 0
    nuovi, impronte_nuove = [], []
    for r in ingresso['risultati']:
        dom = (r.get('fonte_dominio') or '').lower().removeprefix('www.')
        t = fl.pulisci(r.get('titolo') or '')
        if not t or not (r.get('link') or '').startswith('http'):
            continue
        if dom in DEBOLI:
            deboli += 1
            continue
        try:
            d = dt.date.fromisoformat((r.get('data') or '')[:10])
        except ValueError:
            vecchi += 1
            continue
        if not (0 <= (G - d).days <= 10):
            vecchi += 1
            continue
        ii = fl.impronte(t, r['link'])
        if r['link'] in link_sito or any(i in visti for i in ii):
            gia += 1
            continue
        visti.update(ii)
        impronte_nuove += ii
        nuovi.append({'canale': CANALE, 'origine': r.get('ricerca', ''), 'nazione': '', 'tema': r.get('ricerca', ''),
                      'fonte_dominio': dom, 'fonte_nome': r.get('fonte_nome') or dom, 'data': d.isoformat(),
                      'titolo': t, 'sommario': (r.get('sommario') or '')[:600], 'link': r['link'], 'forte': 1, 'nome': 0})

    primo = len(cand['candidati'])
    for k, x in enumerate(nuovi):
        x['n'] = primo + k
    esito = {'ricerche': ingresso.get('ricerche', 0), 'risultati': len(ingresso['risultati']), 'candidati_nuovi': len(nuovi),
             'gia_visti_o_sul_sito': gia, 'vecchi_o_senza_data': vecchi, 'fonti_deboli_scartate': deboli,
             'numeri': [primo, primo + len(nuovi) - 1] if nuovi else []}
    print(CANALE + ': %(risultati)d risultati · candidati nuovi %(candidati_nuovi)d · già visti o già sul sito '
          '%(gia_visti_o_sul_sito)d · vecchi %(vecchi_o_senza_data)d · fonti deboli scartate %(fonti_deboli_scartate)d' % esito)
    for x in nuovi:
        print('  %(n)d  %(data)s  %(fonte_nome)s  %(titolo)s' % x)
    if PROVA:
        return

    cand['candidati'] += nuovi
    cand['esiti'][CANALE] = esito
    cand['esiti']['candidati'] = len(cand['candidati'])
    with open(p_cand, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(cand, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(p_visti, 'a', encoding='utf-8', newline='\n') as f:
        for i in impronte_nuove:
            f.write('%s %s\n' % (GIORNO, i))
    r = leggi(p_cand)
    assert [c['n'] for c in r['candidati']] == list(range(len(r['candidati']))), 'numeri dei candidati non in fila'
    assert r['esiti'][CANALE] == esito
    print('file scritto e riletto: %s' % p_cand)


if __name__ == '__main__':
    main()
