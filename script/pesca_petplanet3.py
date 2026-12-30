# -*- coding: utf-8 -*-
"""Terzo giro (ramo prova-petplanet): TUTTI i nomi letti in PETplanet 2021-2026, uno per uno.
Per ogni nome: chi ne ha scritto nell'ultimo anno (Google News) e qual è il suo sito, con la via per leggerne le novità.
Uso: python script/pesca_petplanet3.py . PARTE TOTALE"""
import csv, glob, html, json, os, re, sys, time, unicodedata, datetime as dt, urllib.parse as up, importlib.util
from concurrent.futures import ThreadPoolExecutor
B = sys.argv[1]; P, T = int(sys.argv[2]), int(sys.argv[3]); D = os.path.join(B, 'dati', 'prova-fonti'); sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
ORA = dt.datetime.now(dt.timezone.utc); Q90 = (ORA - dt.timedelta(90)).date().isoformat(); Q365 = (ORA - dt.timedelta(365)).date().isoformat()
EDZ = {'es-419': 'es-419', 'pt-BR': 'pt-419', 'pt-PT': 'pt-150', 'zh-CN': 'zh-Hans', 'zh-TW': 'zh-Hant'}
CTX = re.compile(r'(plast|kunststof|plást|bott|botel|bouteil|flasch|garraf|şişe|pack|packag|verpack|envas|emball|imball|embal|ambalaj|recycl|recicl|ricicl|rezykl|preform|resin|polym|polím|polyest|closure|\bcaps?\b|mou?ld|extru|bevera|getränk|bebida|bevand|water|wasser|\bPET\b|rPET|塑|瓶|ボトル|包装|بلاست|عبوات)', re.I)
def leggi(u, giri=2):
    for k in range(giri):
        c, b, e = pf.leggi(u)
        if not (e and re.search('429|503', e)): break
        time.sleep(20)
    return b, e
def voci(b):
    tg = lambda e: e.tag.split('}')[-1].lower() if isinstance(e.tag, str) else ''; o = []
    for it in pf.radice(b).iter():
        if tg(it) not in ('item', 'entry'): continue
        f = {}
        for c in it: f.setdefault(tg(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f and d is None: d = pf.data(pf.testo(f[k]))
        src = f.get('source'); o.append((d.date().isoformat() if d else '', F.pulisci(pf.testo(f.get('title')))[:180], F.pulisci(pf.testo(f.get('description')))[:200], (src.get('url') or '') if src is not None else '', pf.testo(src) if src is not None else ''))
    return o
def piatto(x): return re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', x.replace('ß', 'ss').replace('ø', 'o').replace('æ', 'ae').replace('ı', 'i')).encode('ascii', 'ignore').decode().lower()).strip()
def notizie(r):
    n, ed = r[0], r[4]; o = {}; stato = []
    for e in dict.fromkeys(['en-US:US'] + ([ed] if ed else [])):
        hl, gl = e.split(':'); time.sleep(1.1)
        b, err = leggi('https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus('"%s" (PET OR rPET OR plastic OR preform OR bottle) when:1y' % n if hl[:2] == 'en' else '"%s" when:1y' % n), hl, gl, gl, EDZ.get(hl, hl.split('-')[0])), 3)
        try: v = voci(b) if b else []
        except Exception: v = []
        stato.append(err or 'ok')
        for d, t, sm, u, nome in v:
            t2 = F.senza_testata(t); dom = re.sub(r'^www\.', '', up.urlparse(u).netloc.lower())
            if F.SPAM.search(dom) or F.SPAM_T.search(t2) or not dom: continue
            nel = (' ' + piatto(n) + ' ') in (' ' + piatto(t2) + ' ') if piatto(n) else n in t2; pet = bool(F.PET.search(t2))
            if pet or (nel and CTX.search(t2)): o[F.norma(t2)] = [d, t2, dom, nome, nel, pet]
    return stato, sorted(o.values(), reverse=True)[:40]
NEWS = re.compile(r'(news|press|media|aktuell|presse|actualit|notizi|noticia|novedad|nieuws|nyhet|haber|blog|新闻|ニュース|novit)', re.I)
def pagina(u):
    c, b, e = pf.leggi(u)
    return b.decode('utf-8', 'replace') if b else ''
def sito(n):
    w = piatto(n).split()
    if not w: return None
    j, h = ''.join(w), '-'.join(w); corti = [j] + ([h] if h != j else []) + ([''.join(w[:2])] if len(w) > 2 else [])
    for tld in ('com', 'de', 'it', 'net', 'eu', 'org', 'fr', 'es', 'ch', 'co.jp', 'com.tr', 'in', 'com.br', 'nl', 'at'):
        for c in corti:
            d = c + '.' + tld; t = ''
            for u in ('https://www.%s/' % d, 'https://%s/' % d):
                t = pagina(u)
                if t: break
            if not t: continue
            ti = F.pulisci((re.search(r'<title[^>]*>(.*?)</title>', t, re.I | re.S) or [0, ''])[1])[:140]
            testo = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', t, flags=re.S | re.I)
            if len(CTX.findall(testo)) + 3 * len(CTX.findall(ti)) < 5 or re.search(r'domain (is )?for sale|buy this domain|parked', testo, re.I): continue
            if piatto(n).split()[0] not in piatto(ti + ' ' + testo[:6000]): continue
            return u, ti, t
    return None
def novita(n):
    x = sito(n)
    if not x: return None
    u, ti, t = x; r = dict(sito=u, titolo=ti, via='', voci=[])
    link = []
    for a in re.finditer(r'<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', t, re.I | re.S):
        h = up.urljoin(u, html.unescape(a.group(1)))
        if (NEWS.search(up.urlparse(h).path) or NEWS.search(F.pulisci(a.group(2)))) and up.urlparse(h).netloc.endswith(up.urlparse(u).netloc.replace('www.', '')): link.append(h)
    r['pagina_novita'] = min(link, key=len) if link else ''
    ff = [up.urljoin(u, html.unescape(h)) for l in re.findall(r'<link\b[^>]+>', t, re.I) if re.search(r'(rss|atom)\+xml', l) for h in re.findall(r'href=["\']([^"\']+)', l) if 'comments' not in h][:2]
    for f in dict.fromkeys(ff + [u + 'feed/', u + 'rss.xml'] + ([r['pagina_novita'].rstrip('/') + '/feed/'] if link else [])):
        c, b, e = pf.leggi(f)
        try: v = [y[:3] for y in voci(b)] if b else []
        except Exception: v = []
        if any(y[0] for y in v): r.update(via='feed ' + f, voci=v[:12]); break
    if not any(y[0] >= Q90 for y in r['voci']):
        c, b, e = pf.leggi(u + 'wp-json/wp/v2/posts?per_page=12&_fields=date,title,excerpt')
        try: v = [(y['date'][:10], F.pulisci(y['title']['rendered']), F.pulisci(y.get('excerpt', {}).get('rendered', ''))[:200]) for y in json.loads(b)]
        except Exception: v = []
        if v and v[0][0] > (r['voci'][0][0] if r['voci'] else ''): r.update(via='wp ' + u, voci=v)
    if not r['voci']:
        sm = pagina(u + 'sitemap.xml'); mappe = re.findall(r'<loc>\s*([^<]+?)\s*</loc>', sm)
        for m in [m for m in mappe if m.endswith('.xml') and re.search(r'news|post|press|blog|sitemap', m)][:4]: sm += pagina(html.unescape(m))
        v = [(d[:10], up.unquote(l.rstrip('/').split('/')[-1]), l) for l, d in re.findall(r'<loc>\s*([^<]+?)\s*</loc>\s*<lastmod>\s*([^<]+)', sm) if NEWS.search(up.urlparse(l).path) and not l.endswith('.xml')]
        if v: r.update(via='mappa ' + u + 'sitemap.xml', voci=sorted(v, reverse=True)[:12])
    r['n90'] = sum(y[0] >= Q90 for y in r['voci']); r['pet365'] = sum(y[0] >= Q365 and bool(F.PET.search(y[1] + ' ' + (y[2] if not y[2].startswith('http') else y[1]))) for y in r['voci'])
    return r
with open(os.path.join(D, 'petplanet3-nomi.tsv'), encoding='utf-8') as f: R = [l.rstrip('\n').split('\t') for l in f][P::T]
print('nomi', len(R), flush=True)
def salva(o):
    with open(os.path.join(D, 'petplanet3%s-%d.json' % ('' if T == 10 else 'z', P)), 'w', encoding='utf-8') as f: json.dump(o, f, ensure_ascii=False, indent=0)
def cauto(f, *a):
    try: return f(*a)
    except Exception as e: return ('errore ' + type(e).__name__, [])
FINE = time.time() + 240
g, w = ThreadPoolExecutor(3), ThreadPoolExecutor(24)
if True:
    fn = [g.submit(cauto, notizie, r) for r in R]; fs = [w.submit(cauto, novita, r[0]) for r in R]
    out = []
    for r, a, b in zip(R, fn, fs):
        
        try: n = a.result(timeout=max(1, FINE - time.time()))
        except Exception: n = ('tempo scaduto', [])
        try: z = b.result(timeout=max(1, FINE - time.time()))
        except Exception: z = None
        out.append(dict(nome=r[0], numeri=int(r[1]), ultimo=r[2], paese=r[3], google=n[0], titoli=n[1], sito=z if isinstance(z, dict) else None))
salva(out); print('scritti', len(out), 'con sito', sum(bool(x['sito']) for x in out), 'con titoli', sum(bool(x['titoli']) for x in out))
sys.stdout.flush(); os._exit(0)
