# -*- coding: utf-8 -*-
"""Prova con i cookie i siti che rimandano in tondo (Köksan) e guarda le date di Cainoba e Resilux. Scrive dati/prova-ditte/biscotti.json."""
import sys, os, re, json, html, http.cookiejar, urllib.request
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
out = {}
for u in ('https://koksan.com/en/koksan-in-the-press', 'https://koksan.com/en/blog-en', 'https://koksan.com/en/news', 'https://cainoba.com/es/actualidad',
          'https://www.resilux.com/en/about-us/news', 'https://www.selenis.com/en/news', 'https://www.petainer.com/insights'):
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    op.addheaders = [('User-Agent', UA), ('Accept-Language', 'en')]
    try:
        with op.open(u, timeout=15) as r:
            t = r.read().decode('utf-8', 'replace')
        s = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S | re.I)
        out[u] = {'url': r.geturl(), 'testo': re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))[:6000],
                  'link': re.findall(r'<a\b[^>]*href=["\']([^"\'#]+)', t)[:150]}
    except Exception as e:
        out[u] = {'errore': repr(e)[:200]}
with open(os.path.join(sys.argv[1], 'dati', 'prova-ditte', 'biscotti.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
