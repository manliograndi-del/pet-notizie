"""Fase D del piano P01: misura la resa di ricerche Google News e feed candidati.

Legge fonti/prova-fase-d.csv (nota, sezione, tipo gn/feed, ricerca o indirizzo, lingua, paese)
e scrive dati/prova-fase-d-AAAA-MM-GG.csv con i titoli degli ultimi 30 giorni.
Uso: py -3 script/prova_fase_d.py .
"""
import csv, sys, os, time, datetime as dt, urllib.parse, importlib.util
from concurrent.futures import ThreadPoolExecutor
base = sys.argv[1] if len(sys.argv) > 1 else '.'
_sp = importlib.util.spec_from_file_location('rt', os.path.join(base, 'script', 'raccolta_titoli.py'))
rt = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(rt)

def main():
    oggi = dt.datetime.now(dt.timezone.utc)
    righe = list(csv.DictReader(open(os.path.join(base, 'fonti', 'prova-fase-d.csv'), encoding='utf-8-sig')))
    def fai(r):
        if r['tipo'] == 'gn':
            time.sleep(3)
            hl, gl = r['lingua'], r['paese']
            q = urllib.parse.quote_plus(r['ricerca_o_url'] + ' when:30d')
            url = f'https://news.google.com/rss/search?q={q}&hl={hl}&gl={gl}&ceid={gl}:{hl.split("-")[0]}'
        else:
            url = r['ricerca_o_url']
        esito, vv = rt.voci(url, oggi)
        return r, esito, vv
    with ThreadPoolExecutor(3) as ex:
        ris = list(ex.map(fai, righe))
    nome = os.path.join(base, 'dati', f'prova-fase-d-{oggi.date().isoformat()}.csv')
    campi = ['nota', 'sezione', 'tipo', 'origine', 'esito', 'fonte_dominio', 'fonte_nome', 'data', 'titolo', 'pet', 'link']
    with open(nome, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campi); w.writeheader()
        for r, esito, vv in ris:
            base_r = dict(nota=r['nota'], sezione=r['sezione'], tipo=r['tipo'], origine=r['ricerca_o_url'], esito=esito)
            if not vv: w.writerow(base_r)
            for v in vv:
                fd = rt.dominio(v['fonte_url']) if v['fonte_url'] else rt.dominio(r['ricerca_o_url'])
                w.writerow(dict(base_r, fonte_dominio=fd, fonte_nome=v['fonte_nome'], data=v['data'], titolo=v['titolo'], pet=v['pet'], link=v['link']))
    print(sum(len(v) for _, _, v in ris), 'titoli da', len(righe), 'ricerche e feed; file', nome)
    print('non ok:', [(r['ricerca_o_url'], e) for r, e, _ in ris if e != 'ok'])

if __name__ == '__main__':
    main()
