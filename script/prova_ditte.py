# -*- coding: utf-8 -*-
"""Prova dei siti delle ditte (elenco di Manlio del 23 dicembre 2026), dai server di GitHub.

Uso: python script/prova_ditte.py .
Legge dati/prova-ditte/siti.tsv (nome, prima pagina, pagine delle notizie da provare) e scrive dati/prova-ditte/esiti.json:
risposta e testo della prima pagina, voci del menu, pagine di notizie trovate, titoli leggibili, feed, articoli WordPress.
"""
import sys, os, time, re, json, html, urllib.parse, importlib.util, traceback
from concurrent.futures import ThreadPoolExecutor
base = sys.argv[1]
sys.argv = [sys.argv[0], base]
sp = importlib.util.spec_from_file_location('na', os.path.join(base, 'script', 'novita_aziende.py'))
na = importlib.util.module_from_spec(sp); sp.loader.exec_module(na)
SEZ = re.compile(r'(news|press|media|blog|magazine|actualit|noticia|notizi|novit|aktuell|neuig|haber|insight|stories|journal|event)', re.I)


def riassunto(t):
    d = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', t, re.I)
    ti = re.search(r'<title[^>]*>(.*?)</title>', t, re.S | re.I)
    return {'titolo': na.pulito(ti.group(1))[:200] if ti else '', 'descr': html.unescape(d.group(1))[:400] if d else '',
            'byte': len(t), 'testo': na.pulito(t)}


def legami(t, u):
    out = {}
    for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', t, re.S | re.I):
        h = re.search(r'href=["\']([^"\'#]+)', m.group(1))
        if h:
            l = urllib.parse.urljoin(u, html.unescape(h.group(1)).strip())
            if l.startswith('http') and na.sito(l) == na.sito(u):
                out.setdefault(l, na.pulito(m.group(2))[:80])
    return out


def leggi_pagina(u, lung):
    t, err = na.pagina(u)
    if err:
        return {'url': u, 'errore': err}, ''
    r = riassunto(t); r['testo'] = r['testo'][:lung]
    r['url'] = u
    r['titoli'] = na.titoli_pagina(t, u)[:12]
    r['date'] = sorted({d[2] for d in na.date_in(na.pulito(t))}, reverse=True)[:5]
    r['feed_dichiarati'] = na.feed_dichiarati(t, u)
    return r, t


def ditta(riga):
    nome, home, altre = (riga.rstrip('\n').split('\t') + ['', ''])[:3]
    es = {'nome': nome, 'home': home}
    try:
        r, t = leggi_pagina(home, 1800)
        es['prima'] = r
        leg = legami(t, home) if t else {}
        es['menu'] = [[v, k] for k, v in leg.items()][:45]
        sez = [k for k, v in leg.items() if SEZ.search(urllib.parse.urlparse(k).path) or SEZ.search(v)]
        sez.sort(key=len)
        prove = altre.split() + [s for s in sez if s not in altre.split()][:4]
        es['notizie'] = [leggi_pagina(u, 1800)[0] for u in prove]
        radice = '%s://%s/' % urllib.parse.urlparse(home)[:2]
        feed = r.get('feed_dichiarati', []) + [f for n in es['notizie'] for f in n.get('feed_dichiarati', [])]
        feed += [radice + 'feed/', radice + 'rss.xml', radice + 'blog/rss.xml', radice + 'en/feed/'] + [u.rstrip('/') + '/feed/' for u in altre.split()]
        es['feed'] = []
        for f in dict.fromkeys(feed):
            s, vv = na.voci_feed(f)
            if s == 'ok':
                vv.sort(reverse=True)
                es['feed'].append({'url': f, 'voci': len(vv), 'ultime': vv[:6]})
        es['wp'] = []
        cod, b, err = na.pf.leggi(radice + 'wp-json/wp/v2/posts?per_page=8&_fields=date,title,link')
        if not err:
            try:
                es['wp'] = [[p['date'][:10], html.unescape(p['title']['rendered']), p['link']] for p in json.loads(b)]
            except Exception:
                pass
        es['mappa'] = []
        for sm in ('sitemap.xml', 'sitemap_index.xml'):
            cod, b, err = na.pf.leggi(radice + sm)
            if err:
                continue
            x = b.decode('utf-8', 'replace')
            figli = re.findall(r'<sitemap>.*?<loc>\s*(.*?)\s*</loc>', x, re.S)
            testi = [x]
            for f in [f for f in figli if re.search(r'post|news|blog|article|press|page', f)][:6] or figli[:3]:
                c, bb, e = na.pf.leggi(html.unescape(f))
                if not e:
                    testi.append(bb.decode('utf-8', 'replace'))
            voci = []
            for y in testi:
                for m in re.finditer(r'<url>(.*?)</url>', y, re.S):
                    l = re.search(r'<loc>\s*(.*?)\s*</loc>', m.group(1), re.S); d = re.search(r'<lastmod>\s*(.*?)\s*</lastmod>', m.group(1), re.S)
                    if l:
                        voci.append((d.group(1)[:10] if d else '', l.group(1)))
            es['mappa_n'] = len(voci)
            es['mappa'] = sorted(voci, reverse=True)[:8]
            es['mappa_notizie'] = sorted([v for v in voci if SEZ.search(v[1])], reverse=True)[:25]
            if voci:
                break
    except Exception:
        es['guasto'] = traceback.format_exc()[-600:]
    return es


if __name__ == '__main__':
    with open(os.path.join(base, 'dati', 'prova-ditte', 'siti.tsv'), encoding='utf-8') as f:
        righe = [r for r in f if r.strip()]
    # al massimo 90 secondi in tutto: chi non ha finito viene scritto come «non finito»
    ex = ThreadPoolExecutor(25)
    fut = [(r, ex.submit(ditta, r)) for r in righe]
    fine = time.time() + 90
    ris = []
    for r, f in fut:
        try:
            ris.append(f.result(timeout=max(0.1, fine - time.time())))
        except Exception:
            ris.append({'nome': r.split('\t')[0], 'guasto': 'non finito in 90 secondi'})
    with open(os.path.join(base, 'dati', 'prova-ditte', 'esiti.json'), 'w', encoding='utf-8') as f:
        json.dump(ris, f, ensure_ascii=False, indent=1)
    print(len(ris), 'siti provati', flush=True)
    os._exit(0)
