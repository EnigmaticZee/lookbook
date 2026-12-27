#!/usr/bin/env python3
"""Free. Run before every push: python3 check.py
Looks for private things in every file git would publish, and for broken file links in the notes.
Extra words to block (names, unannounced plans) go in .private-words, one a line. That file never leaves this computer."""
import re, subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parent; git = lambda *a: subprocess.run(['git', '-C', str(R), *a], capture_output=True, text=True, check=True).stdout
files = sorted(set(git('ls-files', '-z', '--cached', '--others', '--exclude-standard').split('\0')) - {''})
PATS = {'computer path': rb'/Users/[A-Za-z]|-Users-[A-Za-z]|/home/[a-z]+/|/private/tmp/', 'email': rb'@(?:gmail|outlook|hotmail|icloud|yahoo|proton|protonmail)\.[a-z]{2,}', 'key': rb'\b(?:sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}:[0-9a-f]{32})\b', 'chat link': rb'\blocal_[0-9a-f]{8}-'}
env = next((p / '.env' for p in (R, *R.parents) if (p / '.env').is_file()), None)
if env:
    for l in env.read_text().splitlines():
        v = l.partition('=')[2].strip().strip('"\'')
        if len(v) > 10: PATS['a real key from .env'] = re.escape(v.encode())
w = R / '.private-words'; words = [x.strip() for x in w.read_text().splitlines() if x.strip()] if w.exists() else []
C = {k: re.compile(v) for k, v in PATS.items()}; W = re.compile(rb'\b(?:' + b'|'.join(re.escape(x.encode()) for x in words) + rb')\b', re.I) if words else None
RAW = {'computer path': b'/Users/', 'email': b'@gmail.'} | ({'a real key from .env': re.compile(rb'\\(.)').sub(rb'\1', PATS['a real key from .env'])} if 'a real key from .env' in PATS else {})
bad = []; TEXT = {'.md', '.py', '.json', '.txt', '.csv', '.html', '.js', '.css', '.cube', ''}
for f in files:
    p = R / f
    if not p.is_file() or f == 'check.py': continue
    b = p.read_bytes(); text = p.suffix.lower() in TEXT
    if text:   # pictures and clips kept inside a page are long runs of letters: skip them
        s = re.sub(rb'base64,[A-Za-z0-9+/=]+|"[A-Za-z0-9+/=]{400,}"', b'', b) if len(b) > 1e6 else b
        hits = [k for k, r in C.items() if r.search(s)] + (['private word'] if W and W.search(s) else [])
    else: hits = [n for n, x in RAW.items() if x in b]   # pictures, clips, sound: exact words only, which is quick
    if len(b) > 95e6: hits.append('too big for GitHub')
    if p.name.startswith('.env'): hits.append('key file')
    bad += [f'{f}: {h}' for h in hits]
for n in ('AGENTS.md', 'STATUS.md', 'DECISIONS.md', 'HOW WE WORK.md', 'README.md', 'looks/HANDOVER.md'):
    t = (R / n).read_text(); base = (R / n).parent
    for x in re.findall(r'`((?:\.\./)?[\w][^`<>*]*?(?:\.(?:md|py|csv|html)|/))`', t):
        if ' ' in x and x.startswith('python3') or 'YYYY' in x or x.startswith('git '): continue
        if not any((d / x).exists() for d in (base, R, R / 'looks', R / 'experiments/model-benchmark')): bad.append(f'{n}: no such file: {x}')
print(f'{len(files)} files checked' + ('' if words else '. No .private-words file here, so names and unannounced plans were not checked: ask him for that list'))
print('\n'.join(bad) if bad else 'Clean: nothing private found.'); sys.exit(bool(bad))
