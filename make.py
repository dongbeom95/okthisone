#!/usr/bin/env python3
"""products.json의 제품마다 index.html을 복사해 001.html 같은 제품 주소 페이지를 만든다."""
import glob, html, json, os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)))
page = open('index.html', encoding='utf-8').read()
products = json.load(open('products.json', encoding='utf-8'))
keep = set()
for p in products:
    if not re.fullmatch(r'\d{3,}', p['no']):
        raise SystemExit(f"번호가 잘못됐어요: {p['no']}")
    title = html.escape(p['name'], quote=True) + ' | 됐고 이거'
    out = page
    swaps = [(r'<title>.*?</title>', f'<title>{title}</title>'),
             (r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{title}">')]
    if os.path.exists(f"img/og-{p['no']}.jpg"):
        swaps.append((r'<meta property="og:image" content=".*?">', f'<meta property="og:image" content="https://okthisone.shop/img/og-{p["no"]}.jpg">'))
    for old, new in swaps:
        out, n = re.subn(old, lambda _: new, out, count=1)
        if n != 1:
            raise SystemExit('index.html에서 제목 태그를 못 찾았어요')
    name = p['no'] + '.html'
    keep.add(name)
    open(name, 'w', encoding='utf-8').write(out)
for f in glob.glob('[0-9]*.html'):
    if f not in keep:
        os.remove(f)
print('만든 페이지:', ', '.join(sorted(keep)))
