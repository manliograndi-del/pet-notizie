# -*- coding: utf-8 -*-
"""Attrezzi comuni della routine giornaliera: che cosa è rumore, che cosa parla di PET, come si riconosce
un titolo già visto, in che lingua è un titolo. Lo usano raccolta_giorno.py e aggiungi_notizie.py.
Solo libreria standard."""
import csv, hashlib, html, os, re

# Rumore per dominio: società di ricerche di mercato, reti sociali, negozi.
SPAM = re.compile(r'(fortunebusinessinsights|imarcgroup|futuremarketinsights|openpr\.com|grandviewresearch|marketresearchfuture|'
                  r'indexbox|wisevoter|facebook\.com|note\.com|marketsandmarkets|mordorintelligence|einpresswire|precedenceresearch|'
                  r'towardspackaging|researchandmarkets|globalgrowthinsights|datainsightsmarket|transparencymarketresearch|'
                  r'alliedmarketresearch|verifiedmarket|businessresearchinsights|coherentmarketinsights|youtube\.com|instagram\.com|'
                  r'tiktok\.com|linkedin\.com|x\.com|pinterest|amazon\.|mercadolibre|ebay\.|alibaba|made-in-china|indiamart|tradeindia)', re.I)
# Rumore per titolo: i «rapporti di mercato».
SPAM_T = re.compile(r'(market size|market share|market to (reach|grow|hit)|CAGR|market (report|outlook|forecast|analysis|trends)|'
                    r'forecast (to )?20\d\d|billion by 20\d\d|market worth|USD [\d.]+ (billion|million) by)', re.I)
# Parole del PET nelle lingue delle ricerche. «PET» solo maiuscolo e come parola intera.
PET = re.compile(r'(\bPET\b|\b[rR]-?PET\b|PET-|PETボトル|ペットボトル|ペット樹脂|PET樹脂|聚酯|瓶片|瓶坯|寶特瓶|宝特瓶|瓶粒|페트|ПЭТ|ПЭТФ|'
                 r'polyethylene terephthalate|tereftalat|preform|pré-?form|Vorformling|bottle-to-bottle|bottle to bottle|'
                 r'ボトルtoボトル|水平リサイクル|보틀투보틀|ขวด|nhựa PET|chai nhựa|phôi|butel[ek]|бутыл|преформ)')
# Nomi di aziende e associazioni del settore.
AZIENDE = re.compile(r'(Indorama|อินโดรามา|Alpek|Plastipak|ALPLA|Alpla|RETAL|Retal|Husky|Sidel|SIPA\b|Krones|KHS\b|Sacmi|SACMI|Netstal|Nissei ASB|'
                     r'Novapet|SASA\b|Sasa Polyester|Köksan|Wankai|万凯|Sanfangxiang|三房巷|三房|Yisheng|逸盛|China Resources Chem|华润化学|华润材料|Rongsheng|荣盛石化|Hengyi|恒逸|Yizheng|仪征化纤|Far Eastern New|FENC|遠東新|'
                     r'UFlex|Uflex|JBF|Dhunseri|Ganesha Ecosphere|Revalyu|Srichakra|Manjushree|Lotte Chemical|롯데케미칼|SK케미칼|SK chemicals|TK케미칼|'
                     r'Carbios|Loop Industries|Eastman|Amcor|Graham Packaging|Ring Container|Pretium|Altium|Logoplaste|Resilux|Petainer|Esterform|'
                     r'Valgroup|Polysmart|Engee|OCTAL|Octal|Sulayr|TorrePet|Extrupet|Safripol|Polyoak|Mpact|PetStar|Envases Universales|'
                     r'Pet Star|Engepack|Professional Recycle|Neo Group|NEO GROUP|Equipolymers|Erema|EREMA|Starlinger|Otto Hofstetter|協栄産業|ウツミ|遠東石塚|豊通ペット|Сенеж|Экопэт|Полиэф|'
                     r'Veolia PET|Biffa|Coca-Cola HBC|Hon Chuan|宏全|紫江|珠海中富|Zhongfu|Abipet|ABIPET|PETCO|Petcore|NAPCOR|Coripet|Corepla|'
                     # le ditte dell'elenco del committente (23 dicembre 2026)
                     r'Polisan|Selenis|\bCaiba\b|Cainoba|Nosoplas|Plastiverd|Greiner[- ]Packaging|\bSGT\b|Axium Packaging|PDG Plastiques|'
                     r'\bDentis\b|Daunia Plast|Nord Pal Plast|Plast Emilia|Puccetti Materie|CGN Preform|Rawoplast|Varioform|'
                     # nomi letti in PETplanet (30 dicembre 2026)
                     r'GR3N|Gr3n|IonKraft|PET to PET|Niagara Bottling|Kl(?:ö|oe)ckner Pentaplast|Koch Technology Solutions|ALBA Tridi|PAGEV|Plan V(?:ale|ALE)\b|RecyClass|Plastics Recyclers Europe|\bMAS (?:extruder|introduces|standardises|launches))')
# Annunci di compravendita e pubblicità in mezzo alle notizie, sito per sito.
ANNUNCI = {'plasticker.de': re.compile(r'(^(Suche|Biete|Kaufe|Verkaufe|Mahlgut|Regranulat|Ballenware|GMB#)|geschreddert|\b\d+([.,]\d+)? ?(t|to|kg)\b)', re.I),
           'pet2pet.at': re.compile(r'(\(m,w,d\)|Mitarbeiter:in|Lehrling|Stellen)', re.I),
           'usinenouvelle.com': re.compile(r'(clef? en main|sachets? préform)', re.I)}
# Parole di mercato e di commercio che contano anche senza la parola «PET».
MERCATO = re.compile(r'(anti-?dumping|antidumping|safeguard|salvaguardia|反倾销|chống bán phá giá|dampingi?|countervailing|'
                     r'resin[ae]? PET|PET resin|PET cips|reçine|paraxylene|\bPTA\b|\bMEG\b|bottle[- ]grade)', re.I)

# Nome leggibile di alcune testate (quando la fonte non lo dà).
TESTATE = {'polimerica.it': 'Polimerica', 'kunststoffweb.de': 'KunststoffWeb', 'canplastics.com': 'Canadian Plastics',
           'polyestertime.com': 'Polyestertime', 'petpla.net': 'PETplanet Insider', 'forum-pet.de': 'Forum PET',
           'resource-recycling.com': 'Resource Recycling', 'wastedive.com': 'Waste Dive', 'circularonline.co.uk': 'Circular Online',
           'waste360.com': 'Waste360', 'recycling-magazine.com': 'Recycling Magazine', 'retalgroup.com': 'RETAL',
           'blog.alpla.com': 'ALPLA', 'plastipak.com': 'Plastipak', 'thepackman.in': 'The Packman', 'plastico.com': 'Plástico',
           'plastech.pl': 'Plastech', 'mundoplast.com': 'Mundoplast', 'packagingmea.com': 'Packaging MEA', 'plastonline.org': 'Plast',
           'petcore-europe.org': 'Petcore Europe', 'alpek.com': 'Alpek', 'ptonline.com': 'Plastics Technology',
           'ssnp.co.jp': 'Shokuhin Sangyo Shimbun', 'buonrendere.it': 'A Buon Rendere', 'assobibe.it': 'Assobibe',
           'embalagemmarca.com.br': 'EmbalagemMarca', 'closedlooppartners.com': 'Closed Loop Partners',
           'renewable-carbon.eu': 'Renewable Carbon News', 'fibre2fashion.com': 'Fibre2Fashion', 'ciel.org': 'CIEL',
           'financialfood.es': 'Financial Food', 'stock.stockstar.com': 'Stockstar', 'futures.stockstar.com': 'Stockstar',
           'm.caizhongshe.cn': 'Caizhongshe', 'cfi.net.cn': 'CFI', 'mk.co.kr': 'Maeil Business', 'euwid-recycling.com': 'EUWID',
           'packaging-journal.de': 'packaging journal', 'indianchemicalnews.com': 'Indian Chemical News',
           'packworld.com': 'Packaging World', 'cehub.jp': 'Circular Economy Hub', 'asiafoodbeverages.com': 'Asia Food Beverages',
           'pandct.com': 'Process and Control Today',
           'plasticjournal.net': 'Plastics Journal', 'commoplast.com': 'CommoPlast', 'replas.org.cn': 'ChinaReplas',
           'zhuansushijie.com': 'Zhuansushijie', 'plaspakasia.com': 'Plaspak Asia', 'sapt.co.za': 'SA Polymer Technology',
           'mrw.co.uk': 'MRW', 'spnews.com': 'Sustainable Packaging News', 'asiafoodjournal.com': 'Asia Food Journal',
           'positivelypet.org': 'Positively PET', 'plasticovirtual.com.br': 'Plástico Virtual', 'envaspres.com': 'Envasprés',
           'impacton.net': 'ImpactOn', 'energydaily.co.kr': 'Energy Daily', 'shokuhin.net': 'Shokuhin Shimbun',
           'odpady-portal.sk': 'Odpady-portal', 'portalkomunalny.pl': 'Portal Komunalny', 'zf.ro': 'Ziarul Financiar',
           'itek.ru': 'InfoTEK',
           'thehindubusinessline.com': 'The Hindu BusinessLine', 'manilastandard.net': 'Manila Standard',
           'manufacturingtodayindia.com': 'Manufacturing Today India',
           'petnology.com': 'PETnology', 'alimarket.es': 'Alimarket', 'usinenouvelle.com': "L'Usine Nouvelle",
           'plasticker.de': 'plasticker', 'packaginginsights.com': 'Packaging Insights'}

_STOP = {
    'it': 'il lo la i gli le di del della dei delle un una che per con non sono alla nel nella sul sulla più è ma anche dal dalla nelle su in al fino a',
    'en': 'the of and to in for on with from is are as by at after over its that this into amid how could when you your get back new may can what not but or will be an while up out despite joins earns warn warns says',
    'de': 'der die das und für mit von im bei auf ein eine ist den dem des nur noch nicht sich auch wird was ab beim vor baut aus laut trotzdem diese zu wächst',
    'es': 'el los las del y en para con por una un que su al se más sus ya',
    'fr': 'le les des du et pour une que sur au est fait comment dans',
    'pt': 'os as do da em para com uma um que no na leva sua',
    'nl': 'het een en van voor met op naar',
    'tr': 've ile için bir bu daha yıl süreyle ek',
}
_STOP = {k: set(v.split()) for k, v in _STOP.items()}
_TLD = {'it': 'it', 'de': 'de', 'at': 'de', 'es': 'es', 'fr': 'fr', 'br': 'pt', 'nl': 'nl', 'jp': 'ja', 'cn': 'zh'}


def pulisci(s):
    """Toglie i marcatori HTML e gli spazi doppi."""
    s = html.unescape(re.sub('<[^>]+>', ' ', s or ''))
    return re.sub(r'\s+', ' ', s).strip()


def senza_testata(titolo):
    """Google News mette « - Testata» in coda al titolo: la toglie."""
    t = pulisci(titolo).replace('""', '"')
    if ' - ' in t:
        t = t.rsplit(' - ', 1)[0].strip(' -|')
    t = re.sub(r'^\d{1,2} [A-Z][a-z]+ 20\d\d (– [\d:]+ CET/CEST )?', '', t)     # krones.com mette la data davanti
    return re.sub(r'^\|\s*', '', t)


def norma(titolo):
    """Forma ridotta di un titolo, per riconoscere lo stesso titolo arrivato da due strade."""
    t = re.sub(r'\s+-\s+[^-]{2,40}$', '', titolo)
    return re.sub(r'[\W_]+', '', t.lower())[:70]


def impronta(testo):
    return hashlib.sha1(testo.encode('utf-8')).hexdigest()[:12]


def impronte(titolo, link):
    """Le due impronte con cui un titolo entra nell'elenco dei già visti: quella del titolo e quella del link."""
    k = norma(titolo)
    return ([impronta('t:' + k)] if k else []) + ([impronta('l:' + link)] if link else [])


def lingua(t, dominio='', registro=None):
    """Lingua di un titolo: dalla scrittura, poi dalle parole più comuni, poi dal dominio."""
    registro = registro or {}
    if re.search(r'[぀-ヿ]', t): return 'ja'
    if re.search(r'[가-힯]', t): return 'ko'
    if re.search(r'[一-鿿]', t): return 'zh'
    if re.search(r'[؀-ۿ]', t): return 'ar'
    if re.search(r'[฀-๿]', t): return 'th'
    if re.search(r'[Ѐ-ӿ]', t): return 'ru'
    if re.search(r'[ăđơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]', t.lower()): return 'vi'
    if re.search(r'[ąęłńśźż]', t.lower()): return 'pl'
    if re.search(r'[ışğİ]', t): return 'tr'
    w = [p for x in re.findall(r"[a-zà-ÿ'’]+", t.lower()) for p in re.split("['’]", x)]
    punti = {k: sum(1 for x in w if x in _STOP[k]) for k in _STOP}
    coda = dominio.rsplit('.', 1)[-1]
    casa = _TLD.get(coda, '')
    if casa in punti and punti[casa] >= 1:
        return casa
    best = max(punti, key=lambda k: (punti[k], k == 'en'))
    if punti[best] >= 2 or (punti[best] == 1 and sorted(punti.values())[-2] == 0):
        return best
    r = registro.get(dominio, '')
    return _TLD.get(coda, '') or (r if len(r) == 2 else '')


def lingue_registro(base):
    with open(os.path.join(base, 'fonti', 'registro-fonti.csv'), encoding='utf-8-sig', newline='') as f:
        return {r['dominio']: r['lingua'] for r in csv.DictReader(f)}


def giudica(titolo, sommario, dominio, pet_gia=False):
    """Che cosa fare di un titolo: '' = scartare, altrimenti (forte, nome).
    forte = parla di PET o di mercato del PET; nome = cita un'azienda del settore."""
    if SPAM.search(dominio or '') or SPAM_T.search(titolo):
        return ''
    if dominio in ANNUNCI and ANNUNCI[dominio].search(titolo):
        return ''
    testo = titolo + ' ' + (sommario or '')
    forte = bool(PET.search(testo)) or bool(MERCATO.search(testo))
    nome = bool(AZIENDE.search(testo))
    if not (forte or nome or pet_gia):
        return ''
    return int(forte), int(nome)
