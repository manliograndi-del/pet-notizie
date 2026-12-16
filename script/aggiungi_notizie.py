# -*- coding: utf-8 -*-
"""Aggiunge al sito le notizie scritte per un giorno e rifà docs/index.html.

Uso:  python script/aggiungi_notizie.py . AAAA-MM-GG [--prova]

Legge:
  dati/giorno/AAAA-MM-GG-candidati.json   i titoli raccolti quel giorno (li scrive raccolta_giorno.py)
  dati/giorno/AAAA-MM-GG-notizie.json     le notizie scritte leggendo quei titoli, così:
    {"notizie": [{"data": "2026-12-14", "tema": "mer", "area": "asia", "paese": "India", "slug": "india-dazio-pet",
                  "titolo": "…", "riga": "…", "fonti": [3, 17], "primo": false}],
     "aggiunte": [{"id": "2026-12-12-vietnam-indagine-pet-importato", "fonti": [5]}],
     "nota": "una riga su com'è andata la giornata"}
  «fonti» sono i numeri «n» dei candidati dello stesso giorno; "2026-12-13:4" indica il candidato 4 di un altro giorno.
  «aggiunte» attacca fonti nuove a una notizia che c'è già. «primo»: true mette la notizia in primo piano.
  «paese» può restare vuoto solo quando l'area è «mondo» (notizia che riguarda più paesi o un paese non detto).
Controlla tutto prima di scrivere (temi, aree, date, fonti che esistono, id non doppi), aggiorna dati/notizie.json
e dati/numeri.json (le chiusure più recenti trovate nei titoli), poi lancia costruisci_sito.py.
Rilanciarlo sullo stesso giorno non raddoppia niente. Con --prova controlla e non scrive.
Solo libreria standard.
"""
import datetime as dt, importlib.util, json, os, re, subprocess, sys

base = sys.argv[1] if len(sys.argv) > 1 else '.'
GIORNO = sys.argv[2]
PROVA = '--prova' in sys.argv
dt.date.fromisoformat(GIORNO)
TEMI = ('fab', 'mer', 'ric', 'tec', 'nor', 'cli', 'sci')   # 'sal' unito a 'sci' il 17 dicembre 2026
AREE = ('eu', 'asia', 'nam', 'lat', 'mea', 'mondo')
try:
    from zoneinfo import ZoneInfo
    OGGI_VERO = dt.datetime.now(ZoneInfo('Europe/Rome')).date().isoformat()
except Exception:
    OGGI_VERO = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)).date().isoformat()

_sp = importlib.util.spec_from_file_location('filtro', os.path.join(base, 'script', 'filtro.py'))
fl = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(fl)


def leggi(percorso):
    with open(percorso, encoding='utf-8') as f:
        return json.load(f)


def scrivi(percorso, dati):
    with open(percorso, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(dati, f, ensure_ascii=False, indent=1)
        f.write('\n')
    assert leggi(percorso) == dati, 'file riletto diverso: ' + percorso


_candidati = {}


def candidato(rif):
    """Il titolo raccolto a cui punta un riferimento: 7 (stesso giorno) oppure "2026-12-13:7"."""
    giorno, n = (GIORNO, rif) if isinstance(rif, int) else (rif.split(':')[0], int(rif.split(':')[1]))
    if giorno not in _candidati:
        _candidati[giorno] = leggi(os.path.join(base, 'dati', 'giorno', giorno + '-candidati.json'))['candidati']
    cc = _candidati[giorno]
    assert 0 <= n < len(cc) and cc[n]['n'] == n, 'candidato che non esiste: %r' % (rif,)
    return cc[n]


def fonte(rif, registro, data_notizia):
    x = candidato(rif)
    t = fl.senza_testata(x['titolo']) if x['canale'] != 'azienda' else fl.pulisci(x['titolo'])
    nome = fl.TESTATE.get(x['fonte_dominio']) or (x.get('fonte_nome') or '').strip(' -') or x['fonte_dominio']
    assert nome and x['link'].startswith('http'), 'fonte incompleta: %r' % (rif,)
    return {'nome': nome, 'dominio': x['fonte_dominio'], 'data': x['data'] or data_notizia, 'titolo': t,
            'lingua': fl.lingua(t, x['fonte_dominio'], registro), 'url': x['link']}


def main():
    registro = fl.lingue_registro(base)
    scritte = leggi(os.path.join(base, 'dati', 'giorno', GIORNO + '-notizie.json'))
    p_notizie = os.path.join(base, 'dati', 'notizie.json')
    notizie = leggi(p_notizie)
    per_id = {n['id']: n for n in notizie}
    nuove = cambiate = 0

    for s in scritte.get('notizie', []):
        for campo in ('data', 'tema', 'area', 'slug', 'titolo', 'riga', 'fonti'):
            assert s.get(campo), 'notizia senza %s: %r' % (campo, s.get('slug'))
        s.setdefault('paese', '')
        assert s['paese'] or s['area'] == 'mondo', 'manca il paese (può restare vuoto solo con area «mondo»): ' + s['slug']
        assert s['tema'] in TEMI and s['area'] in AREE, 'tema o area sconosciuti: ' + s['slug']
        assert re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', s['slug']), 'slug non valido: ' + s['slug']
        d = dt.date.fromisoformat(s['data'])
        assert d <= dt.date.fromisoformat(GIORNO), 'data nel futuro: ' + s['slug']
        assert (dt.date.fromisoformat(GIORNO) - d).days <= 10, 'data troppo vecchia per una notizia del giorno: ' + s['slug']
        ff, visti = [], set()
        for rif in s['fonti']:
            f = fonte(rif, registro, s['data'])
            if f['url'] not in visti:
                visti.add(f['url'])
                ff.append(f)
        nuova = {'id': s['data'] + '-' + s['slug'], 'data': s['data'], 'tema': s['tema'], 'area': s['area'],
                 'paese': s['paese'], 'titolo': s['titolo'].strip(), 'riga': s['riga'].strip(), 'fonti': ff}
        if s.get('primo'):
            nuova['primo'] = True
        nuova['aggiunta'] = OGGI_VERO     # il giorno in cui entra nel sito: serve al riquadro «Novità di oggi»
        if nuova['id'] in per_id:
            assert per_id[nuova['id']]['titolo'] == nuova['titolo'], 'id già usato da un\'altra notizia: ' + nuova['id']
            continue                  # già aggiunta in un giro precedente
        if nuova.get('primo'):
            for n in notizie:
                n.pop('primo', None)
        notizie.insert(0, nuova)
        per_id[nuova['id']] = nuova
        nuove += 1

    for a in scritte.get('aggiunte', []):
        assert a['id'] in per_id, 'aggiunta a una notizia che non esiste: ' + a['id']
        n = per_id[a['id']]
        gia = set(f['url'] for f in n['fonti'])
        for rif in a['fonti']:
            f = fonte(rif, registro, n['data'])
            if f['url'] not in gia:
                gia.add(f['url'])
                n['fonti'].append(f)
                cambiate += 1

    # il numero del giorno: per ogni voce vale la chiusura più recente
    p_numeri = os.path.join(base, 'dati', 'numeri.json')
    numeri = leggi(p_numeri) if os.path.exists(p_numeri) else []
    numeri_nuovi = 0
    p_cand = os.path.join(base, 'dati', 'giorno', GIORNO + '-candidati.json')
    for c in (leggi(p_cand).get('numeri', []) if os.path.exists(p_cand) else []):
        vecchio = next((x for x in numeri if x['nome'] == c['nome']), None)
        if vecchio is None:
            numeri.append(c)
            numeri_nuovi += 1
        elif c['data'] > vecchio['data']:
            numeri[numeri.index(vecchio)] = c
            numeri_nuovi += 1

    print('giorno %s: %d notizie nuove, %d fonti aggiunte a notizie già scritte, %d numeri aggiornati%s' % (
        GIORNO, nuove, cambiate, numeri_nuovi, ' (prova: niente scritto)' if PROVA else ''))
    if PROVA:
        return
    scrivi(p_notizie, notizie)
    scrivi(p_numeri, numeri)
    subprocess.run([sys.executable, os.path.join(base, 'script', 'costruisci_sito.py'), base, GIORNO], check=True)


if __name__ == '__main__':
    main()
