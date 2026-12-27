#!/usr/bin/env python3
"""Builds one download per look: looks/packs/NAME/ and looks/packs/NAME.zip. Free. Run from anywhere: python3 looks/build_packs.py [NAME ...]
A pack holds the exact requests, their input pictures, samples, settings.json, START HERE.md, and the two tools in pack-tools/.
The Lens looks come from looks.json; the night city looks keep the requests, inputs and samples already in packs/, and get fresh settings, guide, tools and zip."""
import json, re, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent; R = HERE.parent; B = R / 'experiments/model-benchmark'; T3 = B / 'three'; OUT = HERE / 'packs'; CLIPS = HERE / 'night-city/clips'
D = json.loads((HERE / 'looks.json').read_text()); NB = 'fal-ai/nano-banana-pro'; SD = 'fal-ai/bytedance/seedance/v1.5/pro/image-to-video'; KL = 'fal-ai/kling-video/v3/standard/image-to-video'
PRICES = {NB: {'usd': .15, 'per': 'picture'}, NB + '/edit': {'usd': .15, 'per': 'picture'}, SD + ' 720p': {'usd': .0259, 'per': 'second'}, SD + ' 1080p': {'usd': .0583, 'per': 'second'}, KL: {'usd': .084, 'per': 'second'},
          'heygen/avatar-6/turbo/image-to-video': {'usd': .05, 'per': 'second'}, 'fal-ai/kling-video/ai-avatar/v2/standard': {'usd': .0562, 'per': 'second'}, 'fal-ai/elevenlabs/tts/eleven-v3': {'usd': .1, 'per': '1,000 letters'}, 'elevenlabs/tts/eleven-v4': {'usd': .1, 'per': '1,000 letters'}}
PSET = {'num_images': 1, 'aspect_ratio': '9:16', 'resolution': '2K', 'output_format': 'png'}
# ---------- the four Lens looks, and the dark version ----------
def lens(k, dark=False):
    d = D[k]; p, m, t, v = d['picture'], d['motion'], d['talk'], d['voice']; sw = lambda s: s
    if dark:
        def sw(s):
            for a, b in D['dark'].items(): s = s.replace(a, b)
            return s
    push = {'fps': 30, 'push': [1, 1.05]}; annex = {'fps': 30, 'speed': .8, 'push': [1, 1.03], 'ease': True, 'grain': 5 / 255}
    return {'picture': {'model_with_refs': p['model_with_refs'], 'model_text_only': p['model_text_only'], 'template': sw(p['head']) + '{scene}{things}{faces}' + p['tail'], 'things': (' ' + sw(p['things'])) if p['things'] else ' The place holds: {things}.', 'needs_things': p['needs_things'], 'faces': D['face_rule'], 'settings': PSET},
            'motion': {'default': m['settings'].get('resolution', 'standard'), 'quality': {m['settings'].get('resolution', 'standard'): {'model': m['model'], 'start_field': m['start_field'], 'min_seconds': m['min_seconds'], 'keep_camera': not m['locked'], 'settings': m['settings']}},
                       'locked': m['head'] + m['locked'] + '{action} ' + m['tail'], 'moving': m['head'] + '{action} ' + m['tail']},
            'talk': {'model': t['model'], 'prompt_field': t['prompt_field'], 'template': t['head'] + '{action}' + t['tail'], 'settings': t['settings']},
            'voice': {'models': {'Chris': v['fox_model'], '*': v['model']}, 'default_voice': 'Bill', 'settings': v['settings']},
            'finish': {'indoor': annex | {'grade': 'day'}, 'outdoor': annex | {'grade': 'night', 'weather': 'drizzle'}, 'talking': {x: y for x, y in annex.items() if x != 'speed'} | {'grade': 'day'}} if 'annex' in k else {'indoor': push, 'outdoor': push}}
P3 = lambda n: T3 / f'pictures/{n}.json'; RC = lambda k, n: HERE / k / 'real calls' / f'{n}.json'
def lens_requests(k, dark=False):
    if dark:
        d = lambda n: HERE / 'rich-ink/real calls/dark' / f'{n}.json'
        return {'picture walk': d('walk__dark__t1'), 'picture kitchen': d('mug__dark__t1'), 'picture speaking 1': P3('speak__dark__t1'), 'picture speaking 2 darker': d('speak__dark__t2'), 'motion walk': d('dark_walk__sd15__t1'), 'motion kitchen': d('dark_mug__sd15__t1'), 'talk speaking': d('v4speak_dark__heygen__t1'), 'voice line': RC('rich-ink', 'voice line')}
    o = {n: RC(k, n) for n in ('motion walk', 'motion kitchen', 'talk speaking', 'voice line', 'voice Fox')}
    if k == 'ink': o |= {'picture walk 1': P3('walk__now__t1'), 'picture walk 2 turn the head': P3('walk__now__t1_fix'), 'picture kitchen 1': P3('mug__now__t1'), 'picture kitchen 2 turn the head': P3('mug__now__t1_fix'), 'picture speaking': RC(k, 'picture speaking')}
    elif k == 'rich-ink': o |= {'picture walk 1': P3('walk__rich__t2'), 'picture walk 2 turn the head': P3('walk__rich__t2_fix'), 'picture kitchen 1': P3('mug__rich__t2'), 'picture kitchen 2 turn the head': P3('mug__rich__t2_fix'), 'picture kitchen 3 rain in the window': P3('mug__rich__rain1'), 'picture kitchen 4 bigger table': P3('mug__rich__table1'), 'picture speaking': RC(k, 'picture speaking')}
    else: o |= {'picture walk': P3('walk__annex__t1'), 'picture kitchen 1': P3('mug__annex__t1'), 'picture kitchen 2 turn the head': P3('mug__annex__t1_fix'), 'picture speaking': P3('speak__annex__t2')}
    return o
def lens_clips(k, dark=False):
    f = 'dark' if dark else {'ink': 'today', 'rich-ink': 'up'}.get(k)
    g = (lambda s: T3 / f'edit/{f}/{s}.mp4') if f else lambda s: sorted((T3 / f'edit/{"cheaper" if k == "cheaper-annex" else "annex"}/cache').glob(f'{s}_*.mp4'), key=lambda p: p.stat().st_mtime)[-1]
    return {'walk.mp4': g('walk'), 'kitchen.mp4': g('mug'), 'speaking (no sound).mp4': g('speak')}
def lens_pics(k, dark=False): s = HERE / ('rich-ink/samples/dark' if dark else f'{k}/samples'); return {f'{n}.jpg': s / f'{n}.jpg' for n in ('walk', 'kitchen', 'speaking')}
# ---------- the night city looks ----------
sys.path.insert(0, str(HERE / 'night-city')); import words as N
def city(style):
    w = N.STYLES[style]; q = lambda model, field, mn, s: {'model': model, 'start_field': field, 'min_seconds': mn, 'settings': s}
    sd = lambda r: q(SD, 'image_url', 4, {'aspect_ratio': '9:16', 'resolution': r, 'camera_fixed': True, 'generate_audio': False}); base = {'fps': 24, 'push': [1, 1.03], 'flicker': True, 'glow': .55, 'grain': w['grain'], 'soft_grain': True}; cube = {'cube': 'red and blue.cube'} if style == 'painted-animation' else {}
    return {'picture': {'model_with_refs': NB + '/edit', 'model_text_only': NB, 'template': w['template'], 'who': w['who'], 'layout': N.LAYOUT, 'things': ' Real worn things: {things}.', 'faces': w['faces'], 'indoor': w['indoor'], 'style_ref': 'inputs/style frame.jpg', 'settings': PSET},
            'motion': {'default': '720p', 'quality': {'720p': sd('720p'), '1080p': sd('1080p'), 'annex': q(KL, 'start_image_url', 3, {'generate_audio': False, 'cfg_scale': .5, 'negative_prompt': N.AVOID})}, 'locked': w['locked'] + '{action}', 'moving': w['moving'] + '{action}'},
            'finish': {'plain': {'fps': 24, 'push': [1, 1]} | cube, 'indoor': base | cube, 'outdoor': base | cube | {'weather': 'rain', 'weather_strength': w['rain']}}}
def still(k): w = N.STILLS[k]; return {'picture': {'model_with_refs': NB + '/edit', 'model_text_only': NB, 'template': w['template'], 'who': w.get('who', ''), 'things': ' Real worn things: {things}.', 'faces': '', 'needs_ref': w.get('needs_ref', False), 'settings': PSET} | ({'style_ref': 'inputs/style frame.jpg'} if w.get('style') else {})}
# ---------- writing a pack ----------
def find(name):
    for p in (B / 'refs' / name, T3 / 'pictures' / name, B / 'setA/voice' / name):
        if p.is_file(): return p
    raise SystemExit(f'input not found: {name}')
def put(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists(): return
    if src.suffix == '.png': Image.open(src).convert('RGB').save(dst, 'JPEG', quality=94)
    elif src.suffix == '.mp4' and src.stat().st_size > 5e6: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-c:v', 'libx264', '-crf', '22', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', str(dst)], check=True)
    else: shutil.copy(src, dst)
def inputs(j, r, w):
    """the request with every web address swapped for a file in inputs/"""
    q = dict(r['request']); made = {}
    def one(u, i):
        n = u.split('?')[0].rsplit('/', 1)[1][22:] if u.startswith('http') else ''; s = find(n)
        nm = N.INPUT_NAMES.get(s.name, s.stem.replace('_', ' ').strip()) + ('.jpg' if s.suffix == '.png' else s.suffix); put(s, w / 'inputs' / nm); made[nm] = str(s); return 'inputs/' + nm
    for k in list(q):
        if k == 'image_urls': q[k] = [one(u, i) for i, u in enumerate(q[k])]
        elif k.endswith('_url'): q[k] = one(q[k], 0)
    return q
def pack(key):
    p = PACKS[key]; w = OUT / key; used = []; keep = p['kind'] != 'lens'
    if not keep: shutil.rmtree(w, ignore_errors=True); (w / 'requests').mkdir(parents=True)
    if keep: used = [(j.stem, json.loads(j.read_text())['model']) for j in sorted((w / 'requests').glob('*.json'))]
    if keep and not used: raise SystemExit(f'{key}: packs/{key}/requests is missing. Get it back from the public repository, looks/packs/{key}')
    for n, j in sorted(p['requests'].items()):
        r = json.loads(j.read_text()); q = inputs(j, r, w); used.append((n, r['model']))
        (w / 'requests' / f'{n}.json').write_text(json.dumps({'model': r['model'], 'request': q} | ({'seed_that_came_back': r['seed']} if r.get('seed') else {}) | {'made_on': r['date'][:10]}, indent=1, ensure_ascii=False))
    for n, s in p['samples'].items(): put(s, w / 'samples' / n)
    s = {'look': p['title'], 'price': p['price']} | p['settings'] | {'prices_usd': PRICES if p['kind'] == 'lens' else {k: v for k, v in PRICES.items() if any(k.startswith(m) for m in {m for _, m in used} | {NB})}}
    if 'cube' in json.dumps(s.get('finish', '')): shutil.copy(HERE / 'night-city/red and blue.cube', w)
    (w / 'settings.json').write_text(json.dumps(s, indent=1, ensure_ascii=False)); (w / 'START HERE.md').write_text(N.guide(p, s, w))
    shutil.copy(HERE / 'pack-tools/make.py', w)
    if s.get('finish'): shutil.copy(HERE / 'pack-tools/finish.py', w)
    bad = [f for f in w.rglob('*') if f.suffix in ('.json', '.md', '.py') and re.search(r'/Users/|fal\.media|FAL_KEY=|@gmail', f.read_text())]
    if bad: raise SystemExit(f'private text in {bad}')
    z = OUT / f'{key}.zip'; z.unlink(missing_ok=True)
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
        for x in sorted(w.rglob('*')):
            if x.is_file(): f.write(x, f'{key}/{x.relative_to(w)}')
    print(f'{key:20s} {len(used):2d} requests  {z.stat().st_size / 1e6:5.1f} MB')
ep = lambda c: f'about C${c:.2f} for an 83-second episode of 17 shots, normal redos included'; mi = 'about C$7.50 a minute at 720p, C$8.50 with 1080p on key shots, C$11 all 1080p, C$15 with Kling, normal redos included'
PACKS = {}
for key, k, dk, title in (('ink', 'ink', 0, 'Ink'), ('upgraded', 'rich-ink', 0, 'Upgraded'), ('upgraded-dark', 'rich-ink', 1, 'Upgraded, dark version'), ('cheaper-annex', 'cheaper-annex', 0, 'Cheaper Annex'), ('annex', 'annex', 0, 'Annex')):
    PACKS[key] = {'title': title, 'price': ep(D[k]['cost_cad']), 'settings': lens(k, dk), 'requests': lens_requests(k, dk), 'samples': lens_pics(k, dk) | lens_clips(k, dk), 'kind': 'lens'}
for k, w in N.STYLES.items(): PACKS[k] = {'title': w['title'], 'price': mi, 'settings': city(k), 'requests': {}, 'samples': {}, 'kind': 'city', 'words': w}
for k, w in N.STILLS.items(): PACKS[k] = {'title': w['title'], 'price': 'about C$0.21 a picture. Only still pictures were tested', 'settings': still(k), 'requests': {}, 'samples': {}, 'kind': 'still', 'words': w}
def levels(style):
    """One zip for each quality level of a night city style, cut from the finished pack in packs/STYLE. Free."""
    src, p = OUT / style, PACKS[style]; full = json.loads((src / 'settings.json').read_text())
    for key, L in N.LEVELS.items():
        with tempfile.TemporaryDirectory() as tmp:
            w = Path(tmp) / f'{style}-{key}'; (w / 'requests').mkdir(parents=True); (w / 'samples').mkdir(); (w / 'inputs').mkdir(); s = json.loads(json.dumps(full))
            q = {k: s['motion']['quality'][k] for k in L['quality']}; s['motion'] |= {'quality': q, 'default': L['quality'][0]}; s['look'] = f"{p['title']}, {L['title']}"; s['price'] = f"about {L['price']} a minute, normal redos included"
            if key == '720p': s['finish'] = {'plain': s['finish']['plain']}
            keep = [src / 'requests' / f'motion {a} {b}.json' for a, b in zip(N.SHOTS, L['motion'])] + sorted((src / 'requests').glob('picture *.json')); used = {NB, NB + '/edit'}
            for f in keep:
                r = json.loads(f.read_text()); shutil.copy(f, w / 'requests'); used.add(r['model'] + (' ' + r['request']['resolution'] if r['model'] == SD else ''))
                for v in r['request'].values():
                    for x in v if isinstance(v, list) else [v]:
                        if isinstance(x, str) and x.startswith('inputs/'): shutil.copy(src / x, w / 'inputs')
            shutil.copy(src / 'inputs/style frame.jpg', w / 'inputs'); s['prices_usd'] = {k: v for k, v in full['prices_usd'].items() if k in used}; assert len(s['prices_usd']) == 2 + len(q), (key, list(s['prices_usd']))
            for a, c in zip(N.SHOTS, L['clips']): shutil.copy(src / 'samples' / f'{a}.jpg', w / 'samples'); shutil.copy(CLIPS / f'{style}_{a}_{c}.mp4', w / 'samples' / f'{a}.mp4')
            if 'cube' in json.dumps(s['finish']): shutil.copy(HERE / 'night-city/red and blue.cube', w)
            for t in ('make.py', 'finish.py'): shutil.copy(HERE / 'pack-tools' / t, w)
            (w / 'settings.json').write_text(json.dumps(s, indent=1, ensure_ascii=False)); (w / 'START HERE.md').write_text(N.guide(p | {'title': s['look'], 'price': s['price'], 'level': L}, s, w))
            bad = [f for f in w.rglob('*') if f.suffix in ('.json', '.md', '.py') and re.search(r'/Users/|fal\.media|FAL_KEY=|@gmail', f.read_text())]
            if bad: raise SystemExit(f'private text in {bad}')
            z = OUT / f'{w.name}.zip'; z.unlink(missing_ok=True)
            with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
                for x in sorted(w.rglob('*')):
                    if x.is_file(): f.write(x, f'{w.name}/{x.relative_to(w)}')
            print(f'{w.name:26s} {len(keep):2d} requests  {z.stat().st_size / 1e6:5.1f} MB')
if __name__ == '__main__':
    for k in sys.argv[1:] or PACKS:
        pack(k)
        if PACKS[k]['kind'] == 'city': levels(k)
