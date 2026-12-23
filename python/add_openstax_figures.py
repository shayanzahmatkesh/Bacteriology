"""Download attributed, locally cached OpenStax educational figures."""
import html
import io
import json
import re
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
FIGURES = [
    (3, '9-1-how-microbes-grow', 'binary_fission', 'binary fission',
     'تقسیم دوتایی باکتری و جدایی کروموزوم‌ها', 'Binary fission and chromosome segregation'),
    (6, '11-6-how-asexual-prokaryotes-achieve-genetic-diversity', 'horizontal_transfer', 'a0f463c2b72a28bb9de87185d0902a13e37c3ea1',
     'مقایسهٔ ترانسفورماسیون، ترانسداکشن و کونژوگاسیون', 'Transformation, transduction, and conjugation'),
    (22, '4-2-proteobacteria', 'rickettsia_cells', '414cb0a923cfc3f93841e7f0ce2902b53fe3b4d5',
     'ریکتزیا ریکتزی در سلول‌های کنه', 'Rickettsia rickettsii in tick cells'),
    (23, '4-4-gram-positive-bacteria', 'actinomyces_comparison', '4c7b6fea1a1087cf3a2e06138ad124a685488363',
     'مقایسهٔ اکتینومایسس، کورینه‌باکتریوم و گاردنرلا', 'Actinomyces, Corynebacterium, and Gardnerella comparison'),
]


def main():
    catalog_path = ROOT / 'figures/external/_external_catalog.json'
    catalog = json.loads(catalog_path.read_text(encoding='utf-8'))
    for chapter, page, key, match, fa, en in FIGURES:
        source = 'https://openstax.org/books/microbiology/pages/' + page
        page_html = urllib.request.urlopen(source, timeout=30).read().decode()
        figure = next(f for f in re.findall(r'<figure\b[\s\S]*?</figure>', page_html)
                      if match.lower() in f.lower())
        img = re.search(r'<img\b[^>]*>', figure).group()
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', img))
        url = 'https://openstax.org' + attrs['data-original-src']
        caption = re.search(r'<figcaption[\s\S]*?</figcaption>', figure).group()
        credit = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', caption))).strip()
        image = Image.open(io.BytesIO(urllib.request.urlopen(url, timeout=30).read())).convert('RGB')
        rel = f'figures/external/ch{chapter:02d}_openstax_{key}.jpg'
        image.save(ROOT / rel, quality=93)
        item = {'chapter': chapter, 'src': rel, 'w': image.width, 'h': image.height,
                'tagFa': fa, 'tagEn': en,
                'captionFa': fa + '؛ منبع: OpenStax Microbiology. توضیحات و اعتبار تصویر در پیوند منبع.',
                'captionEn': credit, 'sourceUrl': source, 'imageUrl': url,
                'attribution': credit, 'license': 'OpenStax Microbiology: CC BY 4.0; see original figure credits',
                'licenseUrl': 'https://creativecommons.org/licenses/by/4.0/'}
        catalog = [f for f in catalog if f['src'] != rel] + [item]
        print(rel, image.size)
    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
