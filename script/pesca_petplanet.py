# -*- coding: utf-8 -*-
"""Chi parla delle ditte del PET (ramo prova-fonti): cerca su Google News, ditta per ditta e nella lingua del paese,
quali siti ne hanno scritto; li confronta con le fonti che abbiamo e prova da vicino gli altri.
Legge dati/prova-fonti/ditte.txt, scrive dati/prova-fonti/ditte.json. Uso: python script/pesca_ditte.py ."""
import csv, json, os, re, sys, time, html, base64, collections, datetime as dt, urllib.parse as up, importlib.util
from concurrent.futures import ThreadPoolExecutor
B = sys.argv[1]; D = os.path.join(B, 'dati', 'prova-fonti'); sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
OGGI = dt.datetime.now(dt.timezone.utc); Q90 = OGGI - dt.timedelta(90)
EDZ = {'es-419': 'es-419', 'pt-BR': 'pt-419', 'pt-PT': 'pt-150', 'zh-CN': 'zh-Hans', 'zh-TW': 'zh-Hant'}
DUE = {'co','com','org','net','gov','ac','edu','or','ne','go','gob','in','gen','gr','web'}
def nd(u):
    h = up.urlparse(u if '//' in u else '//' + u).netloc.lower().split(':')[0].split('@')[-1]
    return re.sub(r'^(www\d?|m|amp)\.', '', h)
def base(d):
    p = d.split('.')
    return '.'.join(p[-3:]) if len(p) > 2 and p[-2] in DUE and len(p[-1]) == 2 else '.'.join(p[-2:])
# il titolo (o il sommario) deve parlare del PET plastica, non della PET tomografia né degli animali
SI = re.compile(F.PET.pattern + r'|ПЕТ|[Пп]реформ|пляш|бутилк|\bпластик|پریفرم|بطری|بريفورم|زجاج|عبوات|بلاستيك|φιάλ|μπουκάλ|προφόρμ|בקבוק|'
                r'프리폼|プリフォーム|瓶胚|吹瓶|再生聚酯|พรีฟอร์ม|बोतल|বোতল|ბოთლ|շշ|[Pp]alack|[Šš]iše|ขวด|bottel|chupa|பாட்டில்|బాటిల్|બોટલ|බෝතල්|ឡដប|ជដប|ဘူး|сав\b|ጠርሙስ|پی ای ٹی')
NO = re.compile(r'(PET[-/ ]?(CT|MRI|MRT|scan|TC|TDM|КТ)|tomogra|tomográ|томограф|onkolog|oncolog|Alzheimer|tumor|radiotr|cyclotron|\bpets\b|\bdogs?\b|\bcats?\b|mascota|veterin|haustier|animal|perro|gato|cane|gatto|KET exam|Cambridge|soudní|preformance)', re.I)
def ok(t): return bool(SI.search(t)) and not NO.search(t) and not F.SPAM_T.search(t)
def leggif(n): return list(csv.DictReader(open(os.path.join(B, n), encoding='utf-8-sig')))
NOTI = collections.defaultdict(set)
for r in leggif('fonti/registro-fonti.csv'):
    if '.' in r['dominio']: NOTI[base(nd(r['dominio']))].add('registro')
for r in leggif('fonti/aziende-novita.csv'): NOTI[base(nd(r['pagina']))].add('aziende')
for r in leggif('fonti/fonti-nuove-2026-12-23.csv'): NOTI[base(nd(r['indirizzo']))].add('elenco del 23 mattina')
N = json.load(open(os.path.join(B, 'dati/notizie.json'), encoding='utf-8')); N = N if isinstance(N, list) else N['notizie']
for x in N:
    for f in x['fonti']: NOTI[base(f['dominio'])].add('gia citato sul sito')
E = json.load(open(os.path.join(D, 'esito.json'), encoding='utf-8'))
for p in E['provati']: NOTI[base(p['dominio'])].add('provato stamattina')
DITTE = []
for l in open(os.path.join(D, 'petplanet-nomi.txt'), encoding='utf-8'):
    if l.startswith('#') or l.count('\t') < 4: continue
    n, rx, ch, ed, qq = l.strip().split('\t', 4)
    DITTE.append((n, re.compile(rx, re.I), ch, [e.split(':') for e in ed.split(',')], qq.split(';;')))
for p in ('pesca.json', 'ditte.json'):
    for x in json.load(open(os.path.join(D, p), encoding='utf-8'))['siti']: NOTI[base(x['dominio'])].add('uscito il 23')
for r in leggif('fonti/ricerca-interna.csv'): NOTI[base(nd(r['dominio']))].add('ricerca interna attiva')
AMI = [(n, rx, ch, hl, gl, q, w) for n, rx, ch, ed, qq in DITTE for hl, gl in ed for q in qq for w in (' when:1y', '')]
PARTE = sys.argv[2]
AMI = [] if PARTE == 'siti' else AMI[int(PARTE)::3]
print('ami', len(AMI), flush=True)
def apri(u, giri=2, pausa=40):
    e = ''
    for k in range(giri):
        c, b, e = pf.leggi(u)
        if e and re.search('429|503', e) and k < giri - 1: time.sleep(pausa); continue
        break
    return b, e
def voci(b):
    root = pf.radice(b); tg = lambda e: e.tag.split('}')[-1].lower() if isinstance(e.tag, str) else ''
    o = []
    for it in root.iter():
        if tg(it) not in ('item', 'entry'): continue
        f = {}
        for c in it: f.setdefault(tg(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f and d is None: d = pf.data(pf.testo(f[k]))
        src = f.get('source'); l = pf.testo(f.get('link')).strip() or (f['link'].get('href', '') if 'link' in f else '')
        o.append(dict(d=d, t=F.pulisci(pf.testo(f.get('title')))[:180], l=l, s=F.pulisci(pf.testo(f.get('description')))[:400], src=src.get('url', '') if src is not None else '', nome=pf.testo(src) if src is not None else ''))
    return o
SP = re.compile(r'(share price|stock|shares|Aktie|\baction\b|bourse|cours |hisse|borsa |dividend|52-week|NYSE|Zacks|earnings|price target)', re.I)
S = collections.defaultdict(lambda: dict(ditte={}, nome='', titoli={}))
diario = []
def gn(am):
    n, rx, ch, hl, gl, q, w = am; time.sleep(1.2)
    u = 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus(q + w), hl, gl, gl, EDZ.get(hl, hl.split('-')[0]))
    b, e = apri(u, 3, 45)
    if e: return am, e, []
    try: return am, 'ok', voci(b)
    except Exception: return am, 'illeggibile', []
with ThreadPoolExecutor(4) as A:
    for am, e, v in A.map(gn, AMI):
        n, rx, ch, hl, gl, q, w = am; buoni = 0
        for x in v:
            t = F.senza_testata(x['t']); dom = nd(x['src']); b = base(dom)
            if not b or '.' not in b or F.SPAM.search(dom) or F.SPAM_T.search(t): continue
            nel = bool(rx.search(t)); pet = ok(t)
            if not (nel or pet): continue
            if ch == 'a' and nel and not pet and not re.search(r'plast|bott|botel|bouteil|flasch|préf|pack|envas|imball|emball|recycl|ricicl|recicl|resin|polym|polím|Wetteren|Klaip|Geel|Portalegre|Rez[ée]|Nogaro|Zoppas|kunststof|verpack|usine|f[aá]bri|plant|impiant|stabiliment', t, re.I): continue
            buoni += 1; y = S[b]; y['nome'] = y['nome'] or x['nome']
            k = F.norma(t)
            if k not in y['titoli']: y['titoli'][k] = [x['d'].date().isoformat() if x['d'] else '', t, n, hl, x['l'], nel, pet, bool(SP.search(t))]
            y['ditte'].setdefault(n, set()).add(k)
        diario.append([n, hl, gl, q, w.strip(), e, len(v), buoni])
print(collections.Counter(x[5] for x in diario), sum(x[6] for x in diario), sum(x[7] for x in diario), flush=True)
def peso(b):
    x = S[b]; return 3 * len(x['ditte']) + sum(1 + t[6] - 0.8 * t[7] for t in x['titoli'].values())
nuovi = sorted((b for b in S if b not in NOTI), key=peso, reverse=True)
print('siti', len(S), 'mai incontrati', len(nuovi), flush=True)
P2 = F.PET; PLA = re.compile(r'(plasti|kunststof|пластик|пласт|塑|プラスチ|플라스틱|packag|imball|emball|envas|embal|verpack|опаков|упаков|opakow|ambalaj|包装|포장|包材|recycl|ricicl|recicl|riciclo|перераб|geri dön|リサイクル|재활용|回收|再生|polym|полимер|聚|bevand|bever|getränk|bebida|boisson|напит|饮料|飲料|음료|PET|chem|化工|化学|화학)', re.I)
def prova(b):
    r = dict(dominio=b); t = ''
    for u in ('https://%s/' % b, 'https://www.%s/' % b):
        c, x, e = pf.leggi(u)
        if x: t = x.decode('utf-8', 'replace'); break
    m = re.search(r'charset=["\']?([\w-]+)', t[:3000])
    if x and m and m.group(1).lower() not in ('utf-8', 'utf8'):
        try: t = x.decode(m.group(1), 'replace')
        except LookupError: pass
    r['apre'] = 'si' if t else e
    m = re.search(r'<title[^>]*>(.*?)</title>', t, re.I | re.S); r['titolo_sito'] = F.pulisci(m.group(1))[:120] if m else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']+)', t, re.I); r['descrizione'] = html.unescape(m.group(1))[:200] if m else ''
    ff = [up.urljoin(u, html.unescape(h)) for l in re.findall(r'<link\b[^>]+>', t, re.I) if re.search(r'(rss|atom)\+xml', l) for h in re.findall(r'href=["\']([^"\']+)', l) if 'comments' not in h][:2]
    for f in dict.fromkeys(ff + [u + 'feed/', u + 'rss', u + 'rss.xml']):
        c, x, e = pf.leggi(f)
        try: v = voci(x) if x else []
        except Exception: v = []
        if v:
            rec = [y for y in v if y['d'] and y['d'] > Q90]
            r.update(feed=f, voci=len(v), voci_90g=len(rec), pet_90g=sum(bool(P2.search(y['t'] + ' ' + y['s'])) for y in rec), settore=round(sum(bool(PLA.search(y['t'])) for y in v) / len(v), 2), esempi=[y['t'] for y in v[:4]]); break
    c, x, e = pf.leggi(u + '?s=PET&feed=rss2')
    try: v = voci(x) if x else []
    except Exception: v = []
    vv = [y for y in v if y['d'] and P2.search(y['t'] + ' ' + y['s'])]
    if v: r.update(interna=len(v), interna_pet_90g=[(y['d'].date().isoformat(), y['t']) for y in vv if y['d'] > Q90][:8], interna_pet=len(vv))
    return r
PROPRI = [x.lower() for x in open(os.path.join(D, 'petplanet-siti.txt'), encoding='utf-8').read().split()] if PARTE == 'siti' else []
def proprio(d):
    r = prova(d); r['noto'] = sorted(NOTI.get(base(d), []))
    for q in ('site:%s when:1y' % d,):
        time.sleep(1); b, e = apri('https://news.google.com/rss/search?q=%s&hl=en-US&gl=US&ceid=US:en' % up.quote_plus(q), 2, 45)
        try: v = voci(b) if b else []
        except Exception: v = []
        r['google_1y'] = [e, len(v), [[y['d'].date().isoformat() if y['d'] else '', y['t']] for y in sorted(v, key=lambda y: str(y['d']), reverse=True)][:8]]
    c, x, e = pf.leggi('https://www.%s/wp-json/wp/v2/posts?per_page=20&_fields=date,link,title' % d)
    if not x: c, x, e = pf.leggi('https://%s/wp-json/wp/v2/posts?per_page=20&_fields=date,link,title' % d)
    try: r['wp'] = [[y['date'][:10], F.pulisci(y['title']['rendered']), y['link']] for y in json.loads(x)][:12]
    except Exception: r['wp'] = []
    return r
with ThreadPoolExecutor(6) as ex: PROPRI = list(ex.map(proprio, dict.fromkeys(PROPRI)))
print('siti propri', len(PROPRI), flush=True)
with ThreadPoolExecutor(32) as ex: PR = {r['dominio']: r for r in ex.map(prova, [b for b in sorted(S, key=peso, reverse=True) if 'registro' not in NOTI.get(b, ()) and 'ricerca interna attiva' not in NOTI.get(b, ())][:300])}
def riga(b):
    x = S[b]; return dict(dominio=b, nome=x['nome'], noto=sorted(NOTI.get(b, [])), peso=round(peso(b), 1), ditte={k: len(v) for k, v in x['ditte'].items()}, titoli_n=len(x['titoli']), titoli=sorted(x['titoli'].values(), reverse=True)[:40], prova=PR.get(b))
out = dict(giorno=OGGI.isoformat(), diario=diario, propri=PROPRI, siti=[riga(b) for b in sorted(S, key=peso, reverse=True)])
p = os.path.join(D, 'petplanet-%s.json' % PARTE)
with open(p, 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=0)
print('scritto', len(json.load(open(p, encoding='utf-8'))['siti']))
