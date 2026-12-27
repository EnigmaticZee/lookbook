"""Builds looks/night-city/index.html, the night city comparison. Free. python3 looks/night-city/page.py"""
import sys, subprocess; from pathlib import Path; from PIL import Image
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H), str(H.parent)]; import words as N, downloads as DL, make_pages as MP
PIC = H / 'pictures'; PIC.mkdir(exist_ok=True); e = MP.e; ST = list(N.STYLES)
SH = {'walk': 'Walking in the street', 'hands': 'Hands at the keyboard', 'room': 'The room'}
LV = [(L['title'], x, L['price'], L['what']) for L, x in zip(N.LEVELS.values(), ('720p', None, '1080p', 'annex'))]; used = lambda st, lv: (st, lv) == N.IN_USE; TAG = '<span class=tag>In use now</span>'
f = lambda st, s, l: f'{st}_{s}_{l or ("1080p" if s == "walk" else "720p-finish")}'
def poster(n):
    o = PIC / f'{n}.jpg'; c = H / 'clips' / f'{n}.mp4'
    if not o.exists() or o.stat().st_mtime < c.stat().st_mtime: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '1', '-i', str(c), '-frames:v', '1', '-vf', 'scale=540:-2', '-q:v', '4', str(o)], check=True)
def vid(n, name): poster(n); return f'<video src="clips/{n}.mp4" poster="pictures/{n}.jpg" controls muted loop playsinline preload="none" aria-label="{e(name)}"></video>'
def still(n): return f'<button class="shot" data-n="{e(n)}" aria-label="Enlarge {e(n)}"><img loading="lazy" src="pictures/{n}.jpg" alt="{e(n)}"></button>'
row = lambda title, cells, cls, n: f'<section><h3>{title}</h3><button class="play">Play all {n} together</button><div class="g {cls}">{"".join(cells)}</div></section>'
T = {k: N.STYLES[k]['title'] for k in ST}
b = '<h1>Night city</h1><p class="lead">A different world: a lone hacker in a city of red and blue neon. The same three shots in three drawn styles, each at four quality levels.</p><br><div class="g g3">'
for k in ST: b += f'<div class="card {"use" if k == ST[0] else ""}"><h3>{T[k]}{"<span class=tag>Our pick</span>" if k == ST[0] else ""}</h3><p>{N.STYLES[k]["what"]}</p>{DL.buttons(k, T[k], "../")}</div>'
b += '</div><p class="dim" style="margin-top:14px">All three cost the same. The price depends on the quality level, from C$7.50 to C$15 a minute. These downloads hold all four levels. Each level also has its own, further down.</p><h2 id="use">Use a style yourself</h2>' + DL.HOW
b += '<h2 id="styles">The three styles</h2><p class="dim">All at 1080p, with the finish: a slow push in, glow, grain, and rain outdoors.</p>'
for s in SH: b += row(SH[s], [MP.fig(vid(f(k, s, '1080p'), T[k]), T[k], '', k == ST[0]).replace('In use now', 'Our pick') for k in ST], 'g3 scroll', 'three')
SAW = {'painted-animation': 'Kling showed his mouth and beard for the whole walk and added a stray puff of steam. Seedance kept his face in shadow.', 'dark-deco': 'The flat drawing held up at every level, with no shading added. The 1080p walk added orange windows at the edges, and Kling added a street lamp with an orange light.', 'rotoscope': 'The darkest of the three. Look at the room on a phone before you choose it.'}
for k in ST:
    b += f'<h2 id="{k}">{T[k]}: four quality levels</h2><p class="dim">{SAW[k]}</p>'
    b += '<div class="g lv">' + ''.join(f'<div class="card {"use" if used(k, q) else ""}"><h3>{L["title"]}{TAG if used(k, q) else ""}</h3><p>{L["what"]}</p><div class="price">{L["price"]}</div><span class="dim">a minute</span>{DL.buttons(f"{k}-{q}", f'{T[k]} {L["title"]}', "../")}</div>' for q, L in N.LEVELS.items()) + '</div>'
    for s in SH: b += row(SH[s], [MP.fig(vid(f(k, s, l), f'{T[k]}, {n}'), n, f'{c} a minute' + MP.small(w), used(k, q)) for q, (n, l, c, w) in zip(N.LEVELS, LV)], 'g3 four scroll', 'four')
b += '<h2 id="cost">What a minute costs</h2>' + MP.table(['Level', 'Motion', 'Price a minute'], [[n + (TAG if q == N.IN_USE[1] else ''), w, c] for q, (n, _, c, w) in zip(N.LEVELS, LV)], (2,)) + '<p class="dim">Estimates for any of the three styles, normal redos included. Pictures are always Nano Banana Pro at 2K, C$0.21 each.</p>'
b += '<h2 id="more">Also tried, as still pictures</h2><p class="dim">One picture each, never animated.</p><div class="g g3">'
for k, w in N.STILLS.items(): b += f'<figure>{still(w["title"])}<figcaption><b>{w["title"]}</b><span>{w["what"]}</span>{DL.buttons(k, w["title"], "../")}</figcaption></figure>'
b += '</div><p class="dim" style="margin-top:14px">We also asked for serious anime, soft hand-painted and painted 3D. All three came out almost the same as Painted Animation, so they are left out.</p>'
b += '<h2 id="made">How each one is made</h2>' + MP.table(['', *T.values()], [['Pictures', 'Nano Banana Pro, from a style frame and our character', 'Nano Banana Pro, from a long style description, then a finished frame', 'Nano Banana Pro, from a blurred layout and a long style description'], ['Motion', *['Seedance 1.5 Pro, or Kling v3 Standard at the top level'] * 3], ['Color', 'Changed to red and blue in the finish', 'As painted', 'As painted'], ['Screens', *['Painted blank. The live programs were added in the edit'] * 3], ['Not tested', *['Talking and voices'] * 3]])
CSS = MP.CSS + DL.CSS + '.lv{grid-template-columns:repeat(4,minmax(0,1fr));margin:26px 0 8px}.lv .card>.dim{margin-bottom:0}.card.use:has(.dl) .tag,.four .tag{background:var(--lamp)}figure.use{border-color:var(--lamp)}@media(max-width:1180px){.lv{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:560px){.lv{grid-template-columns:1fr}}.four{grid-template-columns:repeat(4,minmax(0,1fr))}@media(max-width:820px){.g3.scroll>*{flex:0 0 62%}}'
nav = [('use', 'Use a style'), ('styles', 'Three styles')] + [(k, T[k]) for k in ST] + [('cost', 'Cost'), ('more', 'Also tried'), ('made', 'How each is made')]
JS = MP.JS.split('\n', 2)[2] + DL.JS   # the first line loads media kept inside the page; here the clips are files
(H / 'index.html').write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Night city</title><style>{CSS}</style><nav>' + ''.join(f'<a href="#{a}">{x}</a>' for a, x in nav) + f'</nav><main>{b}</main><dialog aria-label="Large picture"><div class="lb"><img alt=""><div class="tabs"></div><div><button class="x">Close</button></div></div></dialog><div id="tip"></div><script>{JS}</script></html>'); print('built', H / 'index.html')
