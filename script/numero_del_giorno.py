# -*- coding: utf-8 -*-
"""Scrive in dati/numeri.json le chiusure dei future cinesi di PET per bottiglie e PTA lette sul web.

Uso:  python script/numero_del_giorno.py . DATA PET VAR_PET PTA VAR_PTA INDIRIZZO TITOLO [--fonte NOME] [--prova]
Esempio: python script/numero_del_giorno.py . 2026-12-31 8098 +6.02 6248 +6.01 https://… "期货收盘：…"

DATA è il giorno di borsa scritto sulla pagina, non quello della ricerca. Le variazioni sono in percentuale, con il segno.
Una chiusura più vecchia di quella salvata, o dello stesso giorno, non cambia niente. Non rifà il sito:
lo fa aggiungi_notizie.py (oppure costruisci_sito.py). Solo libreria standard.
"""
import argparse, datetime as dt, json, os, re

p = argparse.ArgumentParser()
for a in ('base', 'data', 'pet', 'var_pet', 'pta', 'var_pta', 'url', 'titolo'):
    p.add_argument(a)
p.add_argument('--fonte', default='JRJ')
p.add_argument('--prova', action='store_true')
a = p.parse_args()

data = dt.date.fromisoformat(a.data)
assert data <= dt.date.today(), 'data nel futuro'
assert data.weekday() < 5, 'sabato o domenica: la borsa è chiusa, ricontrollare la data'
assert a.url.startswith('https://'), 'serve un indirizzo https'

percorso = os.path.join(a.base, 'dati', 'numeri.json')
with open(percorso, encoding='utf-8') as f:
    numeri = json.load(f)

cambiati = 0
for nome, valore, var in (('PET per bottiglie', a.pet, a.var_pet), ('PTA', a.pta, a.var_pta)):
    assert re.fullmatch(r'\d{4,5}', valore), 'prezzo da scrivere intero, senza punti: ' + valore
    assert re.fullmatch(r'[+-]\d{1,2}(\.\d+)?', var), 'variazione da scrivere come +1.25 o -0.80: ' + var
    assert abs(float(var)) <= 15, 'variazione troppo grande, ricontrollare: ' + var
    i = next(i for i, x in enumerate(numeri) if x['nome'] == nome)
    if a.data <= numeri[i]['data']:
        print('%s: resta la chiusura del %s' % (nome, numeri[i]['data']))
        continue
    numeri[i] = {'nome': nome, 'dove': 'future quotati in Cina', 'valore': '{:,}'.format(int(valore)).replace(',', '.'),
                 'unita': 'yuan per tonnellata', 'variazione': var.replace('-', '−').replace('.', ',') + '%',
                 'verso': 'giu' if var[0] == '-' else 'su', 'data': a.data, 'fonte': a.fonte, 'url': a.url,
                 'titolo_fonte': a.titolo}
    cambiati += 1
    print('%s: %s (%s), chiusura del %s' % (nome, numeri[i]['valore'], numeri[i]['variazione'], a.data))

if cambiati and not a.prova:
    with open(percorso, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(numeri, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(percorso, encoding='utf-8') as f:
        assert json.load(f) == numeri, 'file riletto diverso'
