#!/usr/bin/env python3
"""Build the public Lookbook site into a folder: python3 looks/site/build.py OUT
Run `python3 looks/make_pages.py looks benchmark` first. The site is public: nothing private goes in."""
import re, shutil, sys
from pathlib import Path
S = Path(__file__).resolve().parent; R = S.parent.parent; O = Path(sys.argv[1])
shutil.copytree(S / 'a', O / 'a', dirs_exist_ok=True); shutil.copy(S / 'index.html', O / 'index.html'); (O / '.nojekyll').touch()
for src, out in (('looks/LOOKS.html', 'looks.html'), ('experiments/model-benchmark/BENCHMARK.html', 'benchmark.html')):
    t = (R / src).read_text()
    for a, b in (('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex,nofollow">'), ('<nav>', '<nav><a href="./">Lookbook</a>')):
        assert a in t, (src, a); t = t.replace(a, b, 1)
    (O / out).write_text(t)
print('built', O)
