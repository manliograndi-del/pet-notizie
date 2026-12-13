# -*- coding: utf-8 -*-
"""Ricava l'indirizzo della fonte originale dai link di Google News.

Uso:  py -3 script/risolvi_link.py .

Legge i link news.google.com in dati/notizie.json e dati/numeri.json, chiede a Google News l'indirizzo vero
e lo salva in dati/link-originali.json (link di Google -> link della fonte). I link già risolti non si richiedono.
Va lanciato sul PC: dal cloud la rete è chiusa. Solo libreria standard.
Google limita le richieste: lo script va piano, fa al massimo 60 link per lancio e si ferma al primo rifiuto.
"""
import base64, json, os, re, sys, time, urllib.parse, urllib.request

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
BISCOTTI = 'CONSENT=YES+cb; SOCS=CAESHAgBEhJnd3NfMjAyMzA4MTAtMF9SQzIaAmVuIAEaBgiAo_CmBg'
PAUSA = 6        # secondi fra un link e l'altro: con 1,2 secondi Google ha chiuso dopo 54 link (13 dicembre 2026)
TETTO = 60       # link al massimo per ogni lancio


def scarica(url, dati=None, extra=None):
    h = {'User-Agent': UA, 'Cookie': BISCOTTI, 'Accept-Language': 'en-US,en;q=0.8'}
    h.update(extra or {})
    with urllib.request.urlopen(urllib.request.Request(url, data=dati, headers=h), timeout=25) as r:
        return r.read().decode('utf-8', 'replace')


def dal_codice(codice):
    """I link vecchi hanno l'indirizzo scritto dentro il codice: basta decodificarlo."""
    try:
        grezzo = base64.urlsafe_b64decode(codice + '=' * (-len(codice) % 4))
    except Exception:
        return ''
    m = re.search(rb'https?://[\x21-\x7e]+', grezzo)
    return m.group(0).decode('ascii') if m else ''


def risolvi(link):
    codice = urllib.parse.urlparse(link).path.rsplit('/', 1)[-1]
    diretto = dal_codice(codice)
    if diretto:
        return diretto
    pagina = ''
    for prefisso in ('https://news.google.com/articles/', 'https://news.google.com/rss/articles/'):
        pagina = scarica(prefisso + codice)
        if 'data-n-a-sg' in pagina:
            break
    firma = re.search(r'data-n-a-sg="([^"]+)"', pagina)
    tempo = re.search(r'data-n-a-ts="([^"]+)"', pagina)
    if not (firma and tempo):
        raise ValueError('pagina senza firma (forse una pagina di consenso)')
    richiesta = ['Fbv4je', '["garturlreq",[["X","X",["X","X"],null,null,1,1,"US:en",null,1,null,null,null,null,null,0,1],'
                 '"X","X",1,[1,1,1],1,1,null,0,0,null,0],"%s",%s,"%s"]' % (codice, tempo.group(1), firma.group(1))]
    corpo = ('f.req=' + urllib.parse.quote(json.dumps([[richiesta]]))).encode('utf-8')
    risposta = scarica('https://news.google.com/_/DotsSplashUi/data/batchexecute', corpo,
                       {'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8'})
    dati = json.loads(risposta.split('\n\n')[1])[:-2]
    url = json.loads(dati[0][2])[1]
    if not url.startswith('http') or 'news.google.com' in url:
        raise ValueError('risposta senza indirizzo')
    return url


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else '.'
    cache_file = os.path.join(base, 'dati', 'link-originali.json')
    cache = {}
    if os.path.exists(cache_file):
        with open(cache_file, encoding='utf-8') as f:
            cache = json.load(f)
    link = []
    with open(os.path.join(base, 'dati', 'notizie.json'), encoding='utf-8') as f:
        link += [x['url'] for n in json.load(f) for x in n['fonti']]
    numeri = os.path.join(base, 'dati', 'numeri.json')
    if os.path.exists(numeri):
        with open(numeri, encoding='utf-8') as f:
            link += [x['url'] for x in json.load(f)]
    da_fare = [u for u in dict.fromkeys(link) if 'news.google.com' in u and not cache.get(u)]
    print('link di Google News: %d da risolvere, %d già fatti' % (len(da_fare), len(cache)))
    if len(da_fare) > TETTO:
        print('  in questo lancio ne faccio %d: gli altri al prossimo' % TETTO)
        da_fare = da_fare[:TETTO]

    def salva():
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(cache, f, ensure_ascii=False, indent=0)

    fatti = errori = di_fila = 0
    for i, u in enumerate(da_fare, 1):
        try:
            cache[u] = risolvi(u)
            fatti += 1
            di_fila = 0
        except Exception as ex:
            errori += 1
            di_fila += 1
            print('  non risolto (%s): %s' % (str(ex)[:80], u[:70]))
            if '429' in str(ex) or di_fila >= 3:
                print('  Google sta limitando le richieste: mi fermo. Rilanciare fra qualche ora, riparte dai link che mancano.')
                break
        if i % 10 == 0:
            salva()
            print('  %d/%d' % (i, len(da_fare)))
        time.sleep(PAUSA)
    salva()
    with open(cache_file, encoding='utf-8') as f:
        riletti = json.load(f)
    print('risolti ora %d, non risolti %d · file riletto: %d indirizzi in %s' % (fatti, errori, len(riletti), cache_file))
    for k, v in list(riletti.items())[:3]:
        print('  esempio:', v)


if __name__ == '__main__':
    main()
