#!/usr/bin/env python3
"""Build the public Lookbook site into a folder: python3 looks/site/build.py OUT
Run `looks/build_packs.py`, `looks/make_pages.py looks benchmark`, `looks/night-city/page.py` and `looks/storybook/build.py` first. The site is public: nothing private goes in."""
import re, shutil, sys
from pathlib import Path
S = Path(__file__).resolve().parent; R = S.parent.parent; O = Path(sys.argv[1])
shutil.copytree(S / 'a', O / 'a', dirs_exist_ok=True); shutil.copy(S / 'index.html', O / 'index.html'); (O / '.nojekyll').touch()
shutil.copytree(R / 'looks/night-city/clips', O / 'night-city/clips', dirs_exist_ok=True); shutil.copytree(R / 'looks/night-city/pictures', O / 'night-city/pictures', dirs_exist_ok=True); (O / 'packs').mkdir(exist_ok=True)
for d in ('clips', 'pictures'): shutil.copytree(R / 'looks/storybook' / d, O / 'storybook' / d, dirs_exist_ok=True)
for z in (R / 'looks/packs').glob('*.zip'): shutil.copy(z, O / 'packs' / z.name)
for src, out in (('looks/night-city/index.html', 'night-city/index.html'), ('looks/storybook/index.html', 'storybook/index.html'), ('looks/LOOKS.html', 'looks.html'), ('experiments/model-benchmark/BENCHMARK.html', 'benchmark.html')):
    t = (R / src).read_text()
    for a, b in (('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,nofollow">'), ('<nav>', f'<nav><a href="{"../" if "/" in out else "./"}">Lookbook</a>')):
        assert a in t, (src, a); t = t.replace(a, b, 1)
    (O / out).write_text(t)
print('built', O)
