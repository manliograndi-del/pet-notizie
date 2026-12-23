# -*- coding: utf-8 -*-
"""Cerca fonti nuove partendo da quelle che abbiamo. Prova una volta, sul ramo prova-fonti: non tocca il sito.

Strade:
 1. collegamenti: dalle fonti del registro (prima pagina, pagine «link/partner/soci», articoli sul PET) ai siti esterni
 2. elenchi: pagine dei media partner delle fiere (dati/prova-fonti/semi-pagine.txt)
 3. cataloghi: ricerca di feed (Feedly) e di podcast (iTunes)
 4. Google News con parole nuove e lingue mai provate; Bing News; GDELT
Poi prova i siti trovati: si apre? ha un feed vivo? quanti titoli sul PET negli ultimi 90 giorni?
Uso: python script/cerca_fonti_nuove.py .
"""
import csv, json, os, re, sys, time, html, collections, datetime as dt, urllib.parse as up, importlib.util
from concurrent.futures import ThreadPoolExecutor
B = sys.argv[1]; D = os.path.join(B, 'dati', 'prova-fonti')
sys.path.insert(0, os.path.join(B, 'script'))
import filtro as F
s = importlib.util.spec_from_file_location('pf', os.path.join(B, 'script', 'prova_feed.py')); pf = importlib.util.module_from_spec(s); s.loader.exec_module(pf)
OGGI = dt.datetime.now(dt.timezone.utc)
SOCIAL = re.compile(r'(facebook|twitter|x\.com$|linkedin|instagram|youtube|youtu\.be|google|gstatic|apple\.com|pinterest|tiktok|whatsapp|t\.me$|telegram|wordpress|w3\.org|schema\.org|gmpg|cloudflare|cookie|onetrust|iubenda|addtoany|sharethis|bit\.ly|vimeo|flickr|issuu|adobe|microsoft|amazon|doubleclick|hubspot|mailchi|list-manage|jquery|bootstrap|creativecommons|wa\.me|line\.me|weibo|qq\.com|baidu|miit\.gov|beian|reddit|threads\.net|bsky|spotify|paypal|eventbrite|zoom\.us|wikipedia|wixpress|shopify|usercentrics|recaptcha|typekit|cdn|github|mozilla|opera\.com|gravatar|feedburner|disqus)', re.I)
def nd(u):
    h = up.urlparse(u if '//' in u else '//' + u).netloc.lower().split(':')[0].split('@')[-1]
    return re.sub(r'^(www\d?|m|amp)\.', '', h)
DUE = {'co','com','org','net','gov','ac','edu','or','ne','go','gob','in','gen'}
def base(d):
    p = d.split('.')
    return '.'.join(p[-3:]) if len(p) > 2 and p[-2] in DUE and len(p[-1]) == 2 else '.'.join(p[-2:])
def apri(u):
    try:
        c, b, e = pf.leggi(u)
    except Exception as x:
        return '', repr(x)[:80]
    if e: return '', str(e)[:80]
    m = re.search(rb'charset=["\']?([\w-]+)', b[:3000]); enc = m.group(1).decode() if m else 'utf-8'
    try: return b.decode(enc, 'replace'), ''
    except LookupError: return b.decode('utf-8', 'replace'), ''
def ancore(t, u):
    for m in re.finditer(r'<a\b[^>]*?href\s*=\s*["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', t, re.I | re.S):
        try: h = up.urljoin(u, html.unescape(m.group(1)).strip())
        except ValueError: continue
        if h.startswith('http'):
            x = m.group(2); alt = ' '.join(re.findall(r'(?:alt|title)=["\']([^"\']+)', x))
            yield h, re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x)) + ' ' + alt).strip()
def ispet(t): return bool(F.PET.search(t) or F.AZIENDE.search(t) or F.MERCATO.search(t))

reg = list(csv.DictReader(open(os.path.join(B, 'fonti', 'registro-fonti.csv'), encoding='utf-8-sig')))
NOTI = {base(nd(r['dominio'])) for r in reg if '.' in r['dominio']}
trov = collections.defaultdict(lambda: collections.defaultdict(set))   # dominio -> strada -> prove
esito = {}
LINKP = re.compile(r'(partner|link|media|member|mitglied|soci\b|associat|supporter|sponsor|network|publication|zeitschrift|rivist|revista|magazine|resources)', re.I)
def cammina(dom, url):
    t, e = apri(url)
    if not t: return dom, e, []
    out = []; dentro = []; art = []; b0 = base(dom)
    def prendi(t, u, tipo):
        for h, a in ancore(t, u):
            d = nd(h)
            if not d or SOCIAL.search(d): continue
            if base(d) != b0: out.append((d, tipo, a[:80], u))
            elif tipo == 'prima pagina':
                if LINKP.search(a[:60]) or LINKP.search(up.urlparse(h).path): dentro.append(h)
                if ispet(a) and len(a) > 25: art.append(h)
    prendi(t, url, 'prima pagina')
    for h in list(dict.fromkeys(dentro))[:4]:
        t2, _ = apri(h)
        if t2: prendi(t2, h, 'pagina link/partner')
    for h in list(dict.fromkeys(art))[:6]:
        t2, _ = apri(h)
        if t2: prendi(t2, h, 'articolo PET')
    return dom, 'ok', out
lav = [(nd(r['dominio']), 'https://' + r['dominio'].split(' ')[0] + ('' if '/' in r['dominio'] else '/')) for r in reg if r['ruolo'] in ('fonte-notizie', 'fonte-riferimento') and '.' in r['dominio']]
az = list(csv.DictReader(open(os.path.join(B, 'fonti', 'aziende-novita.csv'), encoding='utf-8-sig')))
lav += [(nd(r['pagina']), r['pagina']) for r in az]
lav += [(nd(u) + '#', u.strip()) for u in open(os.path.join(D, 'semi-pagine.txt')) if u.strip()]
with ThreadPoolExecutor(24) as ex:
    for dom, e, out in ex.map(lambda x: cammina(*x), lav):
        esito[dom] = e
        for d, tipo, a, u in out:
            if base(d) not in NOTI: trov[base(d)][tipo].add((dom, a, u))
print('collegamenti: letti', sum(v == 'ok' for v in esito.values()), 'su', len(esito), 'domini nuovi', len(trov), flush=True)
# anche i siti nati dagli elenchi delle fiere
# 3 cataloghi
FEEDLY = ['PET packaging','plastics','plastic packaging','plastics recycling','recycling','bottled water','beverage packaging','packaging','polymers','petrochemicals','blow molding','injection molding','kunststoff','verpackung','recyclage plastique','emballage','plásticos','envases','embalagem','reciclaje','reciclagem','tworzywa sztuczne','opakowania','plastik ambalaj','пластик','упаковка','полимеры','プラスチック','包装','塑料','플라스틱','materie plastiche','imballaggi','riciclo','packaging news','waste management','circular economy','soft drinks','polyester','rPET']
def feedly(q):
    t, e = apri('https://cloud.feedly.com/v3/search/feeds?count=60&query=' + up.quote(q))
    try: r = json.loads(t)['results']
    except Exception: return q, e or 'illeggibile', []
    return q, 'ok', [(x.get('website') or x.get('feedId', '')[5:], x.get('title', ''), x.get('subscribers', 0), x.get('lastUpdated', 0), x.get('feedId', '')[5:]) for x in r]
FEEDTROV = {}
cat = {}
for q in FEEDLY:
    q, e, r = feedly(q); cat['feedly ' + q] = e + ' %d' % len(r); time.sleep(.5)
    for w, t, n, l, f in r:
        d = base(nd(w))
        if d and d not in NOTI and not SOCIAL.search(d) and l and OGGI.timestamp() * 1000 - l < 60 * 864e5:
            trov[d]['catalogo feed'].add((q, t, str(n))); FEEDTROV.setdefault(d, []).append(f)
pod = []
for q in ['PET recycling', 'plastics recycling', 'plastics industry', 'packaging podcast', 'recycled plastic', 'beverage packaging', 'chemical recycling plastics', 'plastica riciclo', 'kunststoff podcast', 'plásticos podcast', 'petrochemicals', 'bottled water industry', 'injection molding podcast', 'polymer podcast']:
    t, e = apri('https://itunes.apple.com/search?media=podcast&limit=30&term=' + up.quote(q))
    try: r = json.loads(t)['results']
    except Exception: cat['podcast ' + q] = e; continue
    cat['podcast ' + q] = 'ok %d' % len(r)
    for x in r: pod.append(dict(nome=x.get('collectionName'), feed=x.get('feedUrl'), ultimo=(x.get('releaseDate') or '')[:10], ricerca=q))
pod = list({p['feed']: p for p in pod if p['feed'] and p['ultimo'] > (OGGI - dt.timedelta(120)).date().isoformat()}.values())
def podpet(p):
    t, e = apri(p['feed']); tt = re.findall(r'<title>(.*?)</title>', t, re.S)[:200]
    p['episodi_pet'] = [html.unescape(re.sub(r'<!\[CDATA\[|\]\]>', '', x)).strip()[:120] for x in tt if F.PET.search(x)][:6]; return p
with ThreadPoolExecutor(12) as ex: pod = list(ex.map(podpet, pod))
print('cataloghi fatti', flush=True)
# 4 Google News: parole nuove, lingue e paesi mai provati
GN = [l.split('|') for l in '''
"PET preformy" OR "butelki PET" OR "recykling PET"|pl|PL
"PET lahve" OR "PET lahví" OR "recyklace PET"|cs|CZ
"PET fľaše" OR "PET fliaš"|sk|SK
"PET palack" OR "PET-palack"|hu|HU
"PET-uri" OR "sticle PET" OR "reciclare PET"|ro|RO
"ПЕТ бутилки" OR "рециклиране на ПЕТ"|bg|BG
"φιάλες PET" OR "ανακύκλωση PET" OR "προπλάσματα PET"|el|GR
"PET ambalaža" OR "PET boce" OR "PET flaše"|sr|RS
"PET ambalaža" OR "PET boce"|hr|HR
"PET plastenke" OR "PET embalaža"|sl|SI
"ПЕТ-пляшки" OR "ПЕТ-преформи" OR "переробка ПЕТ"|uk|UA
"PET-flaskor" OR "PET-flaska" OR "rPET"|sv|SE
"PET-flasker" OR "rPET" OR "plastflasker"|no|NO
"PET-flasker" OR "rPET" plast|da|DK
"PET-pullo" OR "PET-muovi" OR "muovipullot" kierrätys|fi|FI
"PET-flessen" OR "rPET" OR "PET-recycling"|nl|NL
"PET-flessen" OR "rPET"|nl|BE
"bouteilles PET" OR "rPET" OR "recyclage du PET"|fr|FR
"bouteilles PET" OR "préformes PET" OR "recyclage PET"|fr|MA
"bouteilles plastiques" PET usine|fr|DZ
"bouteilles en plastique" PET recyclage|fr|CI
"PET" recyclage bouteilles|fr|TN
"garrafas PET" OR "rPET" OR "pré-formas"|pt-PT|PT
"botellas PET" OR "rPET" OR "preformas PET"|es|ES
"botellas PET" OR "rPET" OR "preformas"|es-419|CL
"botellas PET" OR "rPET" OR "preformas"|es-419|PE
"botellas PET" OR "rPET" OR "preformas"|es-419|AR
"botellas PET" OR "rPET" OR "preformas"|es-419|CO
"botellas PET" OR "rPET" reciclaje|es-419|EC
"botellas PET" OR "rPET" reciclaje|es-419|GT
"resina PET" OR "indústria do PET" OR "PET reciclado"|pt-BR|BR
"זכוכית PET" OR "בקבוקי PET" OR "פיקדון בקבוקים"|he|IL
"عبوات PET" OR "بي إي تي" OR "بولي إيثيلين تيريفثاليت"|ar|EG
"إعادة تدوير" زجاجات PET OR "قوارير بلاستيكية" مصنع|ar|SA
"بطری پت" OR "پریفرم" OR "گرید بطری"|fa|IR
"پلاسٹک بوتلیں" PET|ur|PK
PET bottle OR preform OR rPET plant|en-PK|PK
PET bottle OR preform OR rPET industry|en-BD|BD
"PET বোতল" OR "প্লাস্টিক বোতল" রিসাইক্লিং|bn|BD
PET bottle OR preform OR rPET|en-LK|LK
"पीईटी बोतल" OR "पेट बोतल" OR "प्लास्टिक बोतल" रीसाइक्लिंग|hi|IN
rPET OR "PET resin" OR preform|en-IN|IN
"botol PET" OR "daur ulang PET" OR "preform"|id|ID
"botol PET" OR "rPET"|ms|MY
rPET OR "PET bottles" OR preform|en-MY|MY
rPET OR "PET bottles" recycling|en-SG|SG
rPET OR "PET bottles" recycling plant|en-PH|PH
"chai PET" OR "phôi PET" OR "hạt nhựa PET"|vi|VN
"ขวด PET" OR "เม็ดพลาสติก PET" OR rPET|th|TH
"PETボトル" 新工場 OR 設備 OR プリフォーム|ja|JP
"PET樹脂" OR "再生PET"|ja|JP
"페트칩" OR "페트 수지" OR "재생 페트"|ko|KR
"PET瓶" 回收 OR 再生 OR 瓶胚|zh-TW|TW
"再生聚酯瓶片" OR "食品级rPET" OR "食品级再生PET"|zh-CN|CN
"瓶坯" OR "吹瓶机" OR "PET瓶"|zh-CN|CN
PET bottles recycling plant|en-KE|KE
PET bottles recycling plant|en-GH|GH
PET bottles recycling OR preform|en-ZA|ZA
PET bottles recycling plant|en-NG|NG
PET bottles recycling|en-UG|UG
PET bottles recycling|en-TZ|TZ
PET bottles recycling plant|en-ET|ET
PET bottles recycling OR rPET|en-AU|AU
PET bottles recycling OR rPET|en-NZ|NZ
PET bottles recycling OR rPET|en-IE|IE
PET bottles recycling OR rPET|en-CA|CA
PET bottles recycling OR rPET|en-GB|GB
"ПЭТ-преформы" OR "ПЭТ-гранулят" OR "вторичный ПЭТ"|ru|RU
"ПЭТ" бутылки завод|ru|KZ
"PET şişe" OR "preform" OR "PET geri dönüşüm"|tr|TR
"stretch blow" OR "stretch-blow" machine bottles|en-US|US
"acetaldehyde" OR "intrinsic viscosity" PET bottle|en-US|US
"tethered caps" OR "neck finish" OR "lightweight bottle" PET|en-US|US
"thermoform" PET trays recycling|en-US|US
"PET foam" OR "PET strapping" OR "PET sheet" plant|en-US|US
"hot-fill" OR "aseptic" PET line|en-US|US
"solid state polycondensation" OR SSP rPET|en-US|US
"PTA" OR "purified terephthalic acid" plant shutdown|en-US|US
"PET preform" mold OR mould order|en-US|US
'''.strip().split('\n')]
EDZ = {'es-419': 'es-419', 'pt-BR': 'pt-419', 'pt-PT': 'pt-150', 'zh-CN': 'zh-Hans', 'zh-TW': 'zh-Hant'}
gnes = []
def gn(q, hl, gl, giorni=90):
    u = 'https://news.google.com/rss/search?q=%s&hl=%s&gl=%s&ceid=%s:%s' % (up.quote_plus('%s when:%dd' % (q, giorni)), hl, gl, gl, EDZ.get(hl, hl.split('-')[0]))
    for k in range(2):
        t, e = apri(u)
        if '429' in e or '503' in e: time.sleep(40); continue
        break
    if e: return e, []
    try: root = pf.radice(re.sub(r'^\s*<\?xml[^>]*\?>', '', t.lstrip('\ufeff')).encode())
    except Exception: return 'illeggibile', []
    o = []
    for it in root.iter('item'):
        s = it.find('source'); d = pf.data(it.findtext('pubDate'))
        o.append((nd(s.get('url', '')) if s is not None else '', s.text if s is not None else '', d.date().isoformat() if d else '', (it.findtext('title') or '')[:160]))
    return 'ok', o
PAROLA = re.compile(F.PET.pattern + r'|ПЕТ|\bPET[- ]|пляш|пластик|بطری|پت|PET|بلاستيك|φιάλ|בקבוק', 0)
def g1(x):
    time.sleep(2); e, o = gn(*x); return x, e, o
GNT = collections.defaultdict(list)
with ThreadPoolExecutor(3) as ex:
    for (q, hl, gl), e, o in ex.map(g1, GN):
        nuovi = set()
        for d, n, da, t in o:
            if F.SPAM.search(d) or F.SPAM_T.search(t) or not PAROLA.search(t): continue
            b = base(d)
            if b not in NOTI: nuovi.add(b); trov[b]['google news'].add((q + ' ' + gl, n or '', t)); GNT[b].append((da, t))
        gnes.append([q, hl, gl, e, len(o), len(nuovi)])
print('google news fatto', flush=True)
gd = {}
for q in ['"PET preforms"', '"rPET"', '"PET resin"', '"PET bottles" recycling', '"polyethylene terephthalate"']:
    t, e = apri('https://api.gdeltproject.org/api/v2/doc/doc?mode=artlist&format=json&maxrecords=250&timespan=3months&query=' + up.quote(q)); time.sleep(8)
    try: r = json.loads(t).get('articles', [])
    except Exception: gd[q] = e or t[:80]; continue
    gd[q] = 'ok %d' % len(r)
    for a in r:
        b = base(nd(a['domain']))
        if b not in NOTI and not F.SPAM.search(b): trov[b]['gdelt'].add((q, a.get('language', ''), a.get('title', '')[:120])); GNT[b].append((a.get('seendate', '')[:8], a.get('title', '')))
# prova
leggi = lambda n: open(os.path.join(D, n), encoding='utf-8').read().split()
mano = {base(nd(x)) for x in leggi('semi-a-mano.txt')}; minati = {base(nd(x)) for x in leggi('semi-minati.txt')}
for x in mano: trov[x]['a mano']
for x in minati: trov[x]['notizie nostre']
def peso(d):
    t = trov[d]; n = len({p[0] for k in ('prima pagina', 'pagina link/partner', 'articolo PET') for p in t.get(k, ())})
    return (3 if 'a mano' in t else 0) + (2 if 'notizie nostre' in t else 0) + n + 2 * min(3, len(t.get('google news', ()))) + 2 * min(2, len(t.get('gdelt', ()))) + (2 if 'catalogo feed' in t else 0) + (2 if any('#' in p[0] for k in t for p in t[k]) else 0)
scelti = sorted((d for d in trov if '.' in d and not F.SPAM.search(d)), key=peso, reverse=True)
scelti = [d for d in scelti if peso(d) >= 2 and d not in NOTI][:1300]
def provaf(u):
    t, e = apri(u)
    if not t or '<' not in t[:200]: return None
    try: root = pf.radice(re.sub(r'^\s*<\?xml[^>]*\?>', '', t.lstrip('\ufeff')).encode())
    except Exception: return None
    tg = lambda e: e.tag.split('}')[-1].lower() if isinstance(e.tag, str) else ''
    v = []
    for it in root.iter():
        if tg(it) not in ('item', 'entry'): continue
        f = {}
        for c in it: f.setdefault(tg(c), c)
        d = None
        for k in ('pubdate', 'published', 'updated', 'date'):
            if k in f: d = pf.data(pf.testo(f[k])); 
            if d: break
        v.append((d, re.sub(r'\s+', ' ', pf.testo(f.get('title')))[:160], re.sub('<[^>]+>', ' ', pf.testo(f.get('description')))[:400]))
    return v or None
def prova(d):
    r = dict(dominio=d)
    t, e = apri('https://' + d + '/'); u = 'https://' + d + '/'
    if not t: t, e2 = apri('https://www.' + d + '/'); u = 'https://www.' + d + '/'
    r['apre'] = 'si' if t else e
    m = re.search(r'<title[^>]*>(.*?)</title>', t, re.I | re.S); r['titolo_sito'] = re.sub(r'\s+', ' ', html.unescape(m.group(1))).strip()[:120] if m else ''
    m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']+)', t, re.I); r['descrizione'] = html.unescape(m.group(1))[:200] if m else ''
    r['pet_in_prima'] = [a[:120] for _, a in ancore(t, u) if len(a) > 20 and F.PET.search(a)][:5]
    ff = [up.urljoin(u, html.unescape(h)) for l in re.findall(r'<link\b[^>]+>', t, re.I) if re.search(r'(rss|atom)\+xml', l) for h in re.findall(r'href=["\']([^"\']+)', l) if 'comments' not in h][:2]
    ff += FEEDTROV.get(d, [])[:2] + [u + 'feed/', u + 'rss', u + 'rss.xml']
    for f in dict.fromkeys(ff):
        v = provaf(f)
        if v:
            q = OGGI - dt.timedelta(90); rec = [x for x in v if x[0] and x[0] > q]
            p = [x for x in rec if F.PET.search(x[1]) or F.PET.search(x[2])]
            r.update(feed=f, voci=len(v), voci_90g=len(rec), pet_90g=len(p), ultimo=max((x[0] for x in v if x[0]), default=None), esempi=[x[1] for x in p][:4]); break
    if r.get('ultimo'): r['ultimo'] = r['ultimo'].date().isoformat()
    r['strade'] = {k: [list(p) for p in list(x)[:6]] for k, x in trov[d].items()}
    r['n_strade'] = {k: len({p[0] for p in x}) for k, x in trov[d].items()}; r['peso'] = peso(d)
    r['gn'] = sorted(set(GNT.get(d, [])), reverse=True)[:6]; r['gn_n'] = len(set(GNT.get(d, [])))
    return r
with ThreadPoolExecutor(32) as ex: P = list(ex.map(prova, scelti))
print('provati', len(P), flush=True)
json.dump(dict(giorno=OGGI.isoformat(), lette=esito, cataloghi=cat, gdelt=gd, google_news=gnes, podcast=pod, n_trovati=len(trov), provati=P,
     altri=[(d, peso(d), list(trov[d])) for d in trov if d not in set(scelti)][:6000]), open(os.path.join(D, 'esito.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0, default=str)
