#!/usr/bin/env python3
"""Builds the Storybook page and its four downloads. Free. python3 looks/storybook/build.py
Page: looks/storybook/index.html. Downloads: looks/packs/storybook-a.zip to -d.zip."""
import json, re, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent)]; import words as N
PACKS = H.parent / 'packs'
def packs():
    for o, p in N.OPT.items():
        with tempfile.TemporaryDirectory() as tmp:
            w = Path(tmp) / N.key(o)
            for d in ('requests', 'inputs', 'samples'): (w / d).mkdir(parents=True)
            shutil.copy(H / 'inputs/style frame.jpg', w / 'inputs'); R = [(f'picture {s}', f'{p["reqs"]} picture {s}') for s in N.SCENES] + [(f'motion {s}', f'{o} motion {s}') for s in N.SCENES] + [(f.stem, f.stem) for f in sorted((H / 'real calls').glob('[vs]*.json'))]
            for n, src in R:
                f = H / 'real calls' / f'{src}.json'; q = json.loads(f.read_text())['request']; shutil.copy(f, w / 'requests' / f'{n}.json')
                for x in q.get('image_urls', []) + [q[k] for k in ('image_url',) if k in q]: shutil.copy(H / x, w / 'inputs')
            for s in N.SCENES: shutil.copy(H / f'clips/{o}_{s}.mp4', w / 'samples' / f'{s}.mp4')
            shutil.copy(H / f'clips/{o}_film.mp4', w / 'samples/sample with narrator.mp4'); shutil.copy(H.parent / 'pack-tools/make.py', w); shutil.copy(H / 'finish.py', w)
            (w / 'settings.json').write_text(json.dumps(N.settings(o), indent=1, ensure_ascii=False)); (w / 'START HERE.md').write_text(N.guide(o))
            bad = [f for f in w.rglob('*') if f.suffix in ('.json', '.md', '.py') and re.search(r'/Users/|fal\.media|FAL_KEY=|@gmail', f.read_text())]
            if bad: raise SystemExit(f'private text in {bad}')
            z = PACKS / f'{w.name}.zip'; z.unlink(missing_ok=True)
            with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
                for x in sorted(w.rglob('*')):
                    if x.is_file(): f.write(x, f'{w.name}/{x.relative_to(w)}')
            print(f'{w.name:14s} {len(R):2d} requests  {z.stat().st_size / 1e6:5.1f} MB')
def page():
    import downloads as DL, make_pages as MP; e = MP.e; O = N.OPT; C = lambda v: f'C${v:.2f}'
    def vid(n, label, snd=False):
        j = H / 'pictures' / f'{n}.jpg'; c = H / 'clips' / f'{n}.mp4'
        if not j.exists() or j.stat().st_mtime < c.stat().st_mtime: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1', '-i', str(c), '-frames:v', '1', '-vf', 'scale=540:-2', '-q:v', '4', str(j)], check=True)
        return f'<video src="clips/{n}.mp4" poster="pictures/{n}.jpg" controls {"" if snd else "muted loop"} playsinline preload="none" aria-label="{e(label)}"></video>'
    tag = lambda o: f'<span class="tag{"" if o == N.PICK else " alt"}">{N.LABEL[o]}</span>' if o in N.LABEL else ''; fig = lambda v, o, note: MP.fig(v, f'{o}. {O[o]["title"]}', note, o == N.PICK).replace('<span class=tag>In use now</span>', '').replace('</b>', tag(o) + '</b>', 1)
    b = '<h1>Storybook</h1><p class="lead">A hand-painted storytelling look in the spirit of 1970s television animation, with a narrator. The same four scenes, made at four prices.</p><br><div class="g lv">'
    b += ''.join(f'<div class="card {"use" if o == N.PICK else ""}"><h3>{o}. {p["title"]}{tag(o)}</h3><p>{p["what"]}</p><p class="dim">{p["painter"]}<br>{p["mover"]}</p><div class="price">{C(p["price"])}</div><span class="dim">a 5 to 6 minute film</span>{DL.buttons(N.key(o), N.name(o), "../")}</div>' for o, p in O.items())
    b += '</div><p class="dim" style="margin-top:14px">Estimates with normal redos included. That is about C$1.15 to C$2.30 a minute. It costs far less than our other looks because nobody talks on screen and the motion is 480p.</p><h2 id="use">Use it yourself</h2>' + DL.HOW
    b += '<h2 id="listen">With the narrator</h2><p class="dim">All four scenes in a row, 17 seconds each. The voice and sounds are the same in all four.</p><section><div class="g g3 four scroll">' + ''.join(fig(vid(f'{o}_film', f'{o} with the narrator', True), o, C(p['price']) + ' a film') for o, p in O.items()) + '</div></section>'
    b += '<h2 id="scenes">Scene by scene</h2>'
    for s, t in N.SCENES.items():
        b += f'<section><h3>{t}</h3>' + ('<p class="dim">The figure of light stands for a holy person, who is never drawn. It is added in code, for free.</p>' if s == 'desert' else '') + '<button class="play">Play all four together</button><div class="g g3 four scroll">' + ''.join(fig(vid(f'{o}_{s}', f'{t}, {o}'), o, p['painter'] + MP.small(p['mover'])) for o, p in O.items()) + '</div></section>'
    b += '<h2 id="saw">What we saw</h2>' + MP.table(['Option', 'What went right and wrong'], [[f'{o}. {p["title"]}', p['saw']] for o, p in O.items()]) + '<p class="dim">Each option was tried once, on four scenes. Finished films were made with A and C only.</p>'
    b += '<h2 id="cost">What a film costs</h2>' + MP.table(['Option', 'Pictures', 'Motion', 'Voice and sound', 'One film'], [[f'{o}. {p["title"]}' + tag(o), *map(C, p['parts']), C(p['price'])] for o, p in O.items()], (1, 2, 3, 4)) + '<p class="dim">Rounded estimates for a new 5 to 6 minute film. The finished film made with C runs 5:59 and cost C$7.43, with most of its narration and sounds reused. From scratch, one that long would be about C$8.40.</p>'
    b += '<h2 id="made">How each one is made</h2>' + MP.table(['', *(f'{o}. {p["title"]}' for o, p in O.items())], [['Pictures', *(p['painter'] for p in O.values())], ['Price a picture', *(C(N.USD[p['pic']][0] * 1.42) for p in O.values())], ['Motion', *(p['mover'] + ', 480p' for p in O.values())], ['Price of 10 seconds', *(C(N.USD[p['mot'] + ' 480p'][0] * 14.2) for p in O.values())], ['Voice', *['ElevenLabs V4, Brian'] * 4], ['Finish', *['Enlarged, sharpened, light film grain'] * 4], ['Not tested', *['People talking on screen'] * 4]]) + "<p class=\"dim\">In A, the walk and the desert were made at 720p, then shrunk to 480p to compare fairly. A's real 480p motion could look slightly softer.</p>"
    css = MP.CSS + DL.CSS + '.lv,.four{grid-template-columns:repeat(4,minmax(0,1fr))}.card.use:has(.dl) .tag,.four .tag,td .tag{background:var(--lamp)}.card:has(.dl) .tag.alt,.four .tag.alt,td .tag.alt{background:#8fc0bd}.four .tag{margin-left:0;display:table}.lv .card>.dim{margin-bottom:0}figure.use{border-color:var(--lamp)}@media(max-width:1180px){.lv{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:560px){.lv{grid-template-columns:1fr}}@media(max-width:820px){.g3.scroll>*{flex:0 0 62%}}'
    nav = [('use', 'Use it'), ('listen', 'With the narrator'), ('scenes', 'Scene by scene'), ('saw', 'What we saw'), ('cost', 'Cost'), ('made', 'How each is made')]; js = MP.JS.split('\n', 2)[2] + DL.JS
    (H / 'index.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Storybook</title><style>{css}</style><nav>' + ''.join(f'<a href="#{a}">{x}</a>' for a, x in nav) + f'</nav><main>{b}</main><dialog aria-label="Large picture"><div class="lb"><img alt=""><div class="tabs"></div><div><button class="x">Close</button></div></div></dialog><div id="tip"></div><script>{js}</script></html>'); print('built', H / 'index.html')
if __name__ == '__main__': packs(); page()
