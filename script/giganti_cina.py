# -*- coding: utf-8 -*-
"""Le notizie dei grandi cinesi della resina PET che le pagine novità non danno allo script normale.

Uso:  python script/giganti_cina.py . [giorni]

Tre strade, tutte pubbliche e senza browser:
1. gli annunci in borsa da cninfo (巨潮资讯, il sito ufficiale degli annunci delle borse di Shanghai e Shenzhen):
   Sanfangxiang (600370), China Resources Chemical Materials (301090), Rongsheng (002493).
   Gli atti di routine (verbali, pareri dei legali, statuti…) si scartano: restano progetti, impianti, conti,
   acquisti, cause, aste delle azioni.
2. la pagina «公司新闻» di China Resources Chemical Materials (crcchem.com): HTML semplice, data nel link.
   Respinge i server di GitHub (HTTP 567, prova del 14 dicembre 2026): si legge solo dal PC, con GIGANTI_CRCCHEM=1.
3. le notizie di Rongsheng: il sito le carica da un file JavaScript pubblico (img.wanwang.xin); si legge quello.
Sinopec Yizheng non è più quotata e il suo sito non risponde: si segue con le ricerche di Google News
(fonti/ricerche-mondo.csv). Sanfangxiang ha la pagina notizie vuota: restano gli annunci.

Restituisce righe nello stesso formato delle pagine novità (canale 'azienda'), così raccolta_giorno.py le
tratta come le altre. Lanciato da solo scrive dati/giganti-cina-AAAA-MM-GG.csv e lo rilegge.
Solo libreria standard.
"""
import csv, datetime as dt, gzip, json, os, re, sys, urllib.parse, urllib.request, zlib

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'

# (azienda, codice, orgId di cninfo, borsa)
BORSA = [
    ('Sanfangxiang (三房巷)', '600370', 'gssh0600370', 'sse'),
    ('China Resources Chemical Materials (华润材料)', '301090', 'nssc1000624', 'szse'),
    ('Rongsheng Petrochemical (荣盛石化)', '002493', '9900015502', 'szse'),
]

# atti di routine: non dicono niente a chi lavora in fabbrica
ROUTINE = re.compile(
    '法律意见|律师事务所|章程|议事规则|股东会.{0,12}(决议|资料)|股东大会.{0,12}(决议|资料)|董事会.{0,12}决议|监事会.{0,12}决议|独立董事|'
    '会议资料|套期保值|外汇衍生品|'
    '受托管理事务报告|保荐|核查意见|募集资金|投资理财|现金管理|互保|担保|会议通知|召开.{0,12}股东|'
    '增加临时提案|投资者关系|集体接待日|股东人数|内部控制|审计委员会|薪酬|任职|辞职|选举|补选|'
    '可转债.{0,6}转股|转股价格|付息|摘要|英文版|更正|补充公告|提示性公告|会计师事务所|'
    '日常关联交易|社会责任报告|ESG|可持续发展报告')


def scarica(url, dati=None, accetta='*/*', rif=None):
    h = {'User-Agent': UA, 'Accept': accetta, 'Accept-Encoding': 'gzip, deflate'}
    if rif:
        h['Referer'] = rif
    if dati is not None:
        h['Content-Type'] = 'application/x-www-form-urlencoded; charset=UTF-8'
        h['X-Requested-With'] = 'XMLHttpRequest'
        dati = urllib.parse.urlencode(dati).encode()
    req = urllib.request.Request(url, data=dati, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        b = r.read()
        enc = (r.headers.get('Content-Encoding') or '').lower()
    if enc == 'gzip' or b[:2] == b'\x1f\x8b':
        b = gzip.decompress(b)
    elif enc == 'deflate':
        b = zlib.decompress(b, -zlib.MAX_WBITS)
    return b.decode('utf-8', 'replace')


def annunci(dal):
    """Annunci in borsa da cninfo, dal giorno 'dal' in poi, senza gli atti di routine."""
    out, esiti = [], {}
    for azienda, codice, org, borsa in BORSA:
        try:
            t = scarica('https://www.cninfo.com.cn/new/hisAnnouncement/query', dict(
                stock=f'{codice},{org}', tabName='fulltext', pageSize='30', pageNum='1', column=borsa,
                category='', plate='', seDate='', searchkey='', secid='', sortName='', sortType='', isHLtitle='true'),
                accetta='application/json, text/javascript, */*', rif='https://www.cninfo.com.cn/new/disclosure/stock')
            aa = json.loads(t).get('announcements') or []
        except Exception as e:
            esiti[azienda + ' · borsa'] = '%s: %s' % (type(e).__name__, e)
            continue
        tenuti = 0
        for a in aa:
            d = dt.datetime.fromtimestamp(a['announcementTime'] / 1000, dt.timezone(dt.timedelta(hours=8))).date()
            titolo = re.sub(r'<[^>]+>', '', a.get('announcementTitle') or '').strip()
            if d < dal or not titolo or ROUTINE.search(titolo):
                continue
            nome = re.sub(r'<[^>]+>', '', a.get('secName') or '').strip()
            if nome and nome not in titolo:
                titolo = f'{nome}（{codice}）：{titolo}'
            out.append(('borsa', d.isoformat(), titolo, 'https://static.cninfo.com.cn/' + a['adjunctUrl'], azienda))
            tenuti += 1
        esiti[azienda + ' · borsa'] = f'ok: {len(aa)} annunci letti, {tenuti} tenuti'
    return out, esiti


def crcchem(dal):
    azienda = 'China Resources Chemical Materials (华润材料)'
    base = 'https://www.crcchem.com/CompanyNews/index.html'
    t = scarica(base, accetta='text/html')
    out, visti = [], set()
    for link, d, testo in re.findall(r'href="([^"]*CompanyNews/(\d{4}-\d\d-\d\d)/\d+\.html)"[^>]*>([\s\S]{0,400}?)</a>', t):
        titolo = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', testo)).strip()
        url = urllib.parse.urljoin(base, link)
        if not titolo or titolo in ('查看更多', '查看详情') or url in visti or dt.date.fromisoformat(d) < dal:
            continue
        visti.add(url)
        out.append(('azienda', d, titolo, url, azienda))
    return out


def rongsheng(dal):
    """Il sito di Rongsheng scrive la pagina «荣盛资讯» da un file JavaScript pubblico: titoli e date stanno lì."""
    azienda = 'Rongsheng Petrochemical (荣盛石化)'
    js = scarica('https://img.wanwang.xin/pubsf/10300/10300580/cdn-static-pages/pages/pc/357412_zh-cn.html.Body.js',
                 rif='https://www.rong-sheng.com/rszx')
    t = re.sub(r'\\u([0-9a-fA-F]{4})', lambda m: chr(int(m[1], 16)), js)
    t = t.replace('\\r', ' ').replace('\\n', ' ').replace('\\"', '"').replace('\\/', '/')
    out, visti = [], set()
    for blocco in re.split(r'<li class="w-list-item', t)[1:]:
        m = re.search(r'data-list-title="([^"]+)"', blocco)
        i = re.search(r'/newsinfo/(\d+)\.html', blocco)
        d = re.search(r'(20\d\d)-(\d\d)-(\d\d)', blocco)
        if not (m and i and d):
            continue
        dd = dt.date(int(d[1]), int(d[2]), int(d[3]))
        url = f'https://www.rong-sheng.com/newsinfo/{i[1]}.html'
        if dd < dal or url in visti:
            continue
        visti.add(url)
        out.append(('azienda', dd.isoformat(), m[1].strip(), url, azienda))
    return out


def tutto(giorni=10, oggi=None):
    """Tutte le righe (canale, data, titolo, link, azienda) e l'esito di ogni strada."""
    oggi = oggi or dt.date.today()
    dal = oggi - dt.timedelta(days=giorni)
    righe, esiti = annunci(dal)
    strade = [('Rongsheng Petrochemical (荣盛石化) · sito', rongsheng)]
    if os.environ.get('GIGANTI_CRCCHEM'):    # crcchem.com respinge i server di GitHub (HTTP 567): solo dal PC
        strade.append(('China Resources Chemical Materials (华润材料) · sito', crcchem))
    for nome, f in strade:
        try:
            vv = f(dal)
            righe += vv
            esiti[nome] = f'ok: {len(vv)} notizie'
        except Exception as e:
            esiti[nome] = '%s: %s' % (type(e).__name__, e)
    return righe, esiti


def main():
    base = sys.argv[1] if len(sys.argv) > 1 else '.'
    giorni = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    righe, esiti = tutto(giorni)
    for k, v in esiti.items():
        print(f'{k}: {v}')
    nome = os.path.join(base, 'dati', 'giganti-cina-%s.csv' % dt.date.today().isoformat())
    with open(nome, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(['canale', 'data', 'azienda', 'titolo', 'link'])
        for c, d, t, l, a in sorted(righe, key=lambda r: r[1], reverse=True):
            w.writerow([c, d, a, t, l])
    with open(nome, encoding='utf-8-sig', newline='') as f:
        n = sum(1 for _ in csv.reader(f)) - 1
    assert n == len(righe)
    print(f'{n} righe in {nome}')
    for c, d, t, l, a in sorted(righe, key=lambda r: r[1], reverse=True):
        print(f'  {d} [{c}] {t}')


if __name__ == '__main__':
    main()
