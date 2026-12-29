#!/usr/bin/env python3
"""제품 사진 옆에 로고를 붙인 공유용 이미지 img/og-001.jpg 를 만든다. 이미 있는 건 건너뛴다. (Pillow 필요)"""
import json, os
from PIL import Image, ImageChops

os.chdir(os.path.dirname(os.path.abspath(__file__)))
base = Image.open('img/og.jpg').convert('RGB')
logo = base.crop(ImageChops.invert(base.convert('L')).point(lambda v: 255 if v > 30 else 0).getbbox())
logo.thumbnail((400, 440))
for p in json.load(open('products.json', encoding='utf-8')):
    path = f"img/og-{p['no']}.jpg"
    if not p.get('image') or os.path.exists(path):
        continue
    out = Image.new('RGB', (1200, 630), 'white')
    out.paste(Image.open(p['image']).convert('RGB').resize((630, 630)), (0, 0))
    out.paste(logo, (630 + (570 - logo.width) // 2, (630 - logo.height) // 2))
    out.save(path, quality=88)
    print('만든 이미지:', path)
