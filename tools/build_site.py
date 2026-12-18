"""Assemble the public site for virtualenergy.co.kr into dist/.

Source pages stay in versions/ (the draft archive). This script copies the
current ones into clean URLs and rewrites the links between them:

  /                -> versions/v4-device-to-grid/index.html      (company homepage, KO)
  /en/             -> versions/v4-device-to-grid/en/index.html   (company homepage, EN)
  /city/           -> versions/v5-energy-city/index.html         (Virtual Energy City, KO)
  /city/en/        -> versions/v5-energy-city/en/index.html      (Virtual Energy City, EN)
  /coming-soon/    -> versions/coming-soon/index.html
  /assets/         -> assets/  (static images, e.g. Notion page covers)

Cloudflare Pages: build command `python3 tools/build_site.py`, output directory `dist`.
"""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'versions'
DIST = ROOT / 'dist'

PAGES = [
    # (source, destination, [(old, new), ...])  -- longest patterns first
    ('v4-device-to-grid/index.html', 'index.html', [
        ('../v5-energy-city/', 'city/'),
        ('../coming-soon/', 'coming-soon/'),
    ]),
    ('v4-device-to-grid/en/index.html', 'en/index.html', [
        ('../../v5-energy-city/en/', '../city/en/'),
        ('../../v5-energy-city/', '../city/'),
        ('../../coming-soon/', '../coming-soon/'),
    ]),
    ('v5-energy-city/index.html', 'city/index.html', [
        ('../v4-device-to-grid/', '../'),
    ]),
    ('v5-energy-city/en/index.html', 'city/en/index.html', [
        ('../../v4-device-to-grid/en/', '../../en/'),
        ('../../v4-device-to-grid/', '../../'),
    ]),
    ('coming-soon/index.html', 'coming-soon/index.html', [
        ('../v4-device-to-grid/', '../'),
    ]),
]


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    for src, dst, rules in PAGES:
        text = (SRC / src).read_text(encoding='utf-8')
        for old, new in rules:
            text = text.replace(old, new)
        for leftover in ('v4-device-to-grid', 'v5-energy-city'):
            if leftover in text:
                raise SystemExit('unrewritten link to %s in %s' % (leftover, src))
        out = DIST / dst
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding='utf-8')
        print('built', '/' + dst.replace('index.html', ''))
    if (ROOT / 'assets').exists():
        shutil.copytree(ROOT / 'assets', DIST / 'assets')
        print('copied /assets/')


if __name__ == '__main__':
    main()
