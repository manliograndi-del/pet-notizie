# -*- coding: utf-8 -*-
"""Pesca multilingua (ramo prova-fonti): tante ricerche sul PET in tante lingue, per vedere da quali siti escono.
Legge dati/prova-fonti/ami.txt, interroga Google News (ultimi 12 mesi) e la ricerca web e notizie di Bing,
conta i siti, li confronta con le fonti che abbiamo e prova da vicino quelli mai incontrati.
Scrive dati/prova-fonti/pesca.json. Uso: python script/pesca_lingue.py ."""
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
AMI = []
for l in open(os.path.join(D, 'ami.txt'), encoding='utf-8'):
    if l.startswith('#') or l.count('|') < 2: continue
    hl, pp, qq = l.strip().split('|', 2)
    for gl in pp.split(','):
        for i, q in enumerate(qq.split(';;')): AMI.append((hl, gl, q, i == 0))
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
S = collections.defaultdict(lambda: dict(ami=set(), lingue=set(), paesi=set(), titoli={}, nome='', motori=set(), preforme=0))
diario = []
def segna(dom, am, motore, v, nome=''):
    b = base(dom)
    if not b or '.' not in b or F.SPAM.search(dom): return
    x = S[b]; hl, gl, q, pre = am
    x['ami'].add((motore, hl, gl, q)); x['lingue'].add(hl.split('-')[0]); x['paesi'].add(gl); x['motori'].add(motore)
    k = F.norma(v['t'])
    if k not in x['titoli']:
        x['titoli'][k] = (v['d'].date().isoformat() if v['d'] else '', F.senza_testata(v['t']) if motore == 'gn' else v['t'], v['l'] if motore != 'gn' else '', hl)
        if re.search(r'pr[eé]-?form|преформ|瓶坯|瓶胚|プリフォーム|프리폼|พรีฟอร์ม|phôi|پریفرم|بريفورم|Vorform|előform', v['t'], re.I): x['preforme'] += 1
    x['nome'] = x['nome'] or nome
def gn(am):
    hl, gl, q, pre = am; time.sleep(1.5)
    u = 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus(q + ' when:1y'), hl, gl, gl, EDZ.get(hl, hl.split('-')[0]))
    b, e = apri(u)
    if e: return am, 'gn', e, []
    try: return am, 'gn', 'ok', voci(b)
    except Exception: return am, 'gn', 'illeggibile', []
def bing(x):
    am, tipo, primo = x; hl, gl, q, pre = am; time.sleep(1)
    lin = hl if '-' in hl and hl != 'es-419' else hl.split('-')[0] + '-' + gl
    if tipo == 'news': u = 'https://www.bing.com/news/search?format=rss&q=%s&mkt=%s&setlang=%s&count=50' % (up.quote_plus(q), lin, hl.split('-')[0])
    else: u = 'https://www.bing.com/search?format=rss&q=%s&mkt=%s&setlang=%s&count=30&first=%d' % (up.quote_plus(q), lin, hl.split('-')[0], primo)
    b, e = apri(u, 2, 20)
    if e: return am, 'bing ' + tipo, e, []
    try: return am, 'bing ' + tipo, 'ok', voci(b)
    except Exception: return am, 'bing ' + tipo, 'illeggibile', []
def vero(l):
    p = up.parse_qs(up.urlparse(l).query)
    return p['url'][0] if 'bing.com' in l and 'url' in p else l
LB = [(a, 'news', 1) for a in AMI] + [(a, 'web', f) for a in AMI for f in (1, 31)]
with ThreadPoolExecutor(4) as A, ThreadPoolExecutor(6) as C:
    fa = A.map(gn, AMI); fb = C.map(bing, LB)
    for am, m, e, v in list(fa) + list(fb):
        buoni = 0
        for x in v:
            testo = x['t'] if m == 'gn' else x['t'] + ' ' + x['s']
            if not ok(testo): continue
            if m == 'gn': dom = nd(x['src'])
            else: x['l'] = vero(x['l']); dom = nd(x['l'])
            buoni += 1; segna(dom, am, m, x, x['nome'])
        diario.append([m, am[0], am[1], am[2], e, len(v), buoni])
for m in ('gn', 'bing news', 'bing web'):
    r = [x for x in diario if x[0] == m]; print(m, len(r), collections.Counter(x[4] for x in r), sum(x[5] for x in r), sum(x[6] for x in r), flush=True)
def peso(b): return len(S[b]['titoli']) + 2 * len(S[b]['lingue']) + 3 * min(2, S[b]['preforme'])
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
with ThreadPoolExecutor(32) as ex: PR = {r['dominio']: r for r in ex.map(prova, nuovi[:900])}
def riga(b):
    x = S[b]; return dict(dominio=b, nome=x['nome'], noto=sorted(NOTI.get(b, [])), titoli_n=len(x['titoli']), preforme=x['preforme'], ami_n=len(x['ami']), lingue=sorted(x['lingue']), paesi=sorted(x['paesi']), motori=sorted(x['motori']), titoli=sorted(x['titoli'].values(), reverse=True)[:12], prova=PR.get(b))
out = dict(giorno=OGGI.isoformat(), diario=diario, siti=[riga(b) for b in sorted(S, key=peso, reverse=True)])
p = os.path.join(D, 'pesca.json')
with open(p, 'w', encoding='utf-8') as f: json.dump(out, f, ensure_ascii=False, indent=0)
print('scritto', len(json.load(open(p, encoding='utf-8'))['siti']))
