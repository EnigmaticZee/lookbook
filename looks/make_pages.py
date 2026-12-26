"""Builds LOOKS.html and BENCHMARK.html (free). Each is one file with every picture, clip and sound inside. python3 looks/make_pages.py [looks|benchmark]"""
import sys, json, csv, base64, subprocess, io, math, html, collections
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import downloads as DL   # build_packs.py first
HERE = Path(__file__).resolve().parent; B = HERE.parent / 'experiments/model-benchmark'; TMP = B / 'review/tmp/pages'; TMP.mkdir(parents=True, exist_ok=True)
D = json.loads((HERE / 'looks.json').read_text()); USE = (HERE / 'IN USE.txt').read_text().split()[0]
MEDIA = {}; JOBS = []
b64 = lambda b: base64.b64encode(b).decode(); e = html.escape
# faces that showed in old test pictures, blacked out on the page only: center x, y, half width, half height (share of the picture)
HIDE = {'reach__nbpro__t1': (.700, .512, .052, .046), 'pass__nbpro__t1': (.722, .322, .066, .052), 'foxstand__nbpro__t1': (.762, .268, .066, .052)}
def pic(p, w=900):
    im = Image.open(p).convert('RGB')
    if Path(p).stem in HIDE:
        x, y, a, b = HIDE[Path(p).stem]; W, H = im.size; m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse(((x - a) * W, (y - b) * H, (x + a) * W, (y + b) * H), fill=255)
        im.paste((6, 7, 9), (0, 0), m.filter(ImageFilter.GaussianBlur(W * .006)))
    im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS); o = io.BytesIO(); im.save(o, 'JPEG', quality=84, optimize=True); return 'data:image/jpeg;base64,' + b64(o.getvalue())
def clip(p, w=720, audio=False, cut=None, start=0):
    for j in JOBS:
        if j[1:2] == (p,) and j[3:] == (w, audio, cut, start): return j[0]   # the same clip is stored once
    k = f'v{len(JOBS)}'; o = TMP / f'{Path(p).stem}_{w}_{audio}_{cut}_{start}_{Path(p).parent.name}.mp4'; JOBS.append((k, p, o, w, audio, cut, start)); return k
def sound(p): k = f'v{len(JOBS)}'; o = TMP / f'{Path(p).stem}.m4a'; JOBS.append((k, p, o, 0, True, None, 0)); return k
def enc(j):
    k, p, o, w, a, cut, st = j
    if not o.exists() or o.stat().st_mtime < Path(p).stat().st_mtime:
        c = ['ffmpeg', '-v', 'error', '-y', '-ss', str(st), '-i', str(p)] + (['-t', str(cut)] if cut else [])
        c += ['-vf', f'scale={w}:-2', '-c:v', 'libx264', '-crf', '25', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart'] if w else ['-vn']
        c += ['-af', 'loudnorm=I=-18:TP=-2', '-ar', '44100', '-c:a', 'aac', '-b:a', '112k'] if a else ['-an']; subprocess.run(c + [str(o)], check=True)
    MEDIA[k] = b64(o.read_bytes())
CSS = '''
:root{--bg:#15171a;--card:#1e2125;--line:#33383e;--ink:#efefef;--dim:#a9afb6;--gold:#e0a83c;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 "Avenir Next",-apple-system,"Segoe UI",sans-serif;overflow-x:hidden}
main{max-width:1560px;margin:0 auto;padding:40px 24px 90px}h1{font-size:clamp(32px,4.6vw,52px);line-height:1.08;margin:0 0 12px;font-weight:700;letter-spacing:-.02em;text-wrap:balance}
[id]{scroll-margin-top:64px}.tw{margin-bottom:16px}h2{font-size:28px;line-height:1.2;margin:72px 0 6px;font-weight:650;text-wrap:balance}h3{font-size:19px;margin:30px 0 10px;font-weight:600}p{max-width:68ch;margin:0 0 12px}.lead{font-size:20px;color:var(--dim)}.dim{color:var(--dim)}
nav{position:sticky;top:0;z-index:5;background:rgba(21,23,26,.95);border-bottom:1px solid var(--line);overflow-x:auto;white-space:nowrap;padding:0 24px}nav a{display:inline-block;padding:13px 14px 13px 0;margin-right:12px;color:var(--dim);text-decoration:none;font-size:15px}nav a:hover{color:var(--ink)}
.g{display:grid;gap:14px}.g4{grid-template-columns:repeat(5,minmax(0,1fr))}.g3{grid-template-columns:repeat(3,minmax(0,1fr))}.g2{grid-template-columns:repeat(2,minmax(0,1fr))}
figure{margin:0;background:var(--card);border-radius:10px;overflow:hidden;border:1px solid var(--line)}figcaption{padding:10px 13px 12px;font-size:15px;line-height:1.4}figcaption b{display:block;font-size:17px}figcaption span{color:var(--dim)}
.shot{display:block;width:100%;padding:0;border:0;background:#000;cursor:zoom-in}.shot img,video{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;background:#000}
.pair{max-width:860px}.two{grid-template-columns:repeat(2,minmax(0,1fr));max-width:940px}small{display:block;color:var(--dim);font-size:13px;font-weight:400;opacity:.85}.tag{display:inline-block;background:var(--gold);color:#17130a;font-weight:700;font-size:13px;border-radius:5px;padding:1px 8px;margin-left:8px;vertical-align:2px}.use{border-color:var(--gold)}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px}.card h3{margin:0 0 4px;font-size:22px}.price{font-size:32px;font-weight:700;line-height:1.1;margin:10px 0 2px}.card p{font-size:16px}
button.play{font:inherit;font-weight:600;background:var(--ink);color:#15171a;border:0;border-radius:8px;padding:9px 16px;margin:0 0 12px;cursor:pointer}button:focus-visible,a:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:16px;font-variant-numeric:tabular-nums}th,td{text-align:left;padding:10px 14px 10px 0;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--dim);font-weight:600;font-size:15px}td.n,th.n{text-align:right}tr.t td{font-weight:700}
audio{width:100%;height:38px;margin-top:8px}.none{display:grid;place-items:center;aspect-ratio:9/16;color:var(--dim);text-align:center;padding:16px;font-size:15px}
.bar{display:grid;grid-template-columns:130px 1fr 84px;gap:12px;align-items:center;margin:12px 0}.bar .r{display:flex;gap:2px;height:26px}.bar i{display:block;height:100%;position:relative}.bar i:last-child{border-radius:0 4px 4px 0}.bar b{text-align:right;font-variant-numeric:tabular-nums}
.key{display:flex;flex-wrap:wrap;gap:6px 20px;font-size:15px;margin:14px 0}.key span:before{content:"";display:inline-block;width:12px;height:12px;border-radius:3px;background:var(--c);margin-right:7px;vertical-align:-1px}
#tip{position:fixed;display:none;background:#000;border:1px solid var(--line);padding:6px 10px;border-radius:6px;font-size:14px;pointer-events:none;z-index:20}
dialog{border:0;padding:0;background:#0c0d0f;color:var(--ink);max-width:none;max-height:none;width:100vw;height:100vh}dialog::backdrop{background:#000}.lb{height:100%;display:flex;flex-direction:column;align-items:center;gap:10px;padding:12px}.lb img{flex:1;min-height:0;max-width:100%;object-fit:contain}.lb div{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}.lb button{font:inherit;font-size:15px;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:7px 13px;cursor:pointer}.lb button.on{background:var(--ink);color:#15171a}
@media(max-width:820px){main{padding:28px 16px 70px}nav{padding:0 16px}.g4,.g3.scroll{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}.g4>*,.g3.scroll>*{flex:0 0 46%;scroll-snap-align:start}.g4.stack{display:grid;grid-template-columns:1fr 1fr;overflow:visible}.g3,.g2{grid-template-columns:1fr}.bar{grid-template-columns:92px 1fr 72px;gap:8px;font-size:15px}h2{margin-top:56px}}
@media(max-width:520px){.g4.stack{grid-template-columns:1fr}}
'''
JS = '''
const M=JSON.parse(document.getElementById('media').textContent);document.querySelectorAll('[data-m]').forEach(v=>{const s=atob(M[v.dataset.m]),a=new Uint8Array(s.length);for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i);v.src=URL.createObjectURL(new Blob([a],{type:v.tagName=='VIDEO'?'video/mp4':'audio/mp4'}))});
document.querySelectorAll('button.play').forEach(b=>{const V=[...b.parentElement.querySelectorAll('video')],w=b.textContent;const off=()=>{b.textContent=w;b.classList.remove('on')},stop=()=>{V.forEach(v=>v.pause());off()};b.onclick=()=>{if(b.textContent!=w)return stop();document.querySelectorAll('video,audio').forEach(v=>v.pause());V.forEach((v,i)=>{v.currentTime=0;v.muted=i>0;v.play()});b.textContent='Stop';b.classList.add('on')};V.forEach(v=>v.addEventListener('ended',()=>{if(V.every(x=>x.ended||x.paused))off()}))});
document.querySelectorAll('audio').forEach(a=>a.addEventListener('play',()=>document.querySelectorAll('audio,video').forEach(x=>x!=a&&x.pause())));
const d=document.querySelector('dialog'),im=d.querySelector('img'),tb=d.querySelector('.tabs');let S=[],k=0;const sh=i=>{k=(i+S.length)%S.length;im.src=S[k].querySelector('img').src;im.alt=S[k].querySelector('img').alt;[...tb.children].forEach((x,j)=>x.classList.toggle('on',j==k))};
document.querySelectorAll('.shot').forEach(b=>b.onclick=()=>{S=[...b.closest('.g').querySelectorAll('.shot')];tb.innerHTML='';S.forEach((s,i)=>{const t=document.createElement('button');t.textContent=s.dataset.n;t.onclick=()=>sh(i);tb.append(t)});d.showModal();sh(S.indexOf(b))});d.querySelector('.x').onclick=()=>d.close();d.addEventListener('keydown',v=>{if(v.key=='ArrowRight')sh(k+1);if(v.key=='ArrowLeft')sh(k-1)});
const tip=document.getElementById('tip');document.querySelectorAll('.bar i').forEach(i=>{i.onmousemove=v=>{tip.style.display='block';tip.textContent=i.dataset.t;tip.style.left=Math.min(v.clientX+12,innerWidth-200)+'px';tip.style.top=v.clientY+14+'px'};i.onmouseleave=()=>tip.style.display='none'});
'''
def page(out, title, nav, body):
    with ThreadPoolExecutor(6) as x: list(x.map(enc, JOBS))
    t = f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}{DL.CSS}</style><nav>' + ''.join(f'<a href="#{a}">{b}</a>' for a, b in nav) + f'</nav><main>{body}</main><dialog aria-label="Large picture"><div class="lb"><img alt=""><div class="tabs"></div><div><button class="x">Close</button></div></div></dialog><div id="tip"></div><script type="application/json" id="media">{json.dumps(MEDIA)}</script><script>{JS}{DL.JS}</script></html>'
    Path(out).write_text(t); print(out, round(len(t) / 1e6, 1), 'MB'); MEDIA.clear(); JOBS.clear()
fig = lambda inner, name, note='', use=False: f'<figure class="{"use" if use else ""}">{inner}<figcaption><b>{e(name)}{"<span class=tag>In use now</span>" if use else ""}</b><span>{note}</span></figcaption></figure>'
shot = lambda p, name, w=900: f'<button class="shot" data-n="{e(name)}" aria-label="Enlarge {e(name)}"><img loading="lazy" src="{pic(p, w)}" alt="{e(name)}"></button>'
vid = lambda k, name: f'<video data-m="{k}" controls playsinline preload="metadata" aria-label="{e(name)}"></video>'
aud = lambda k: f'<audio data-m="{k}" controls preload="metadata"></audio>'
def table(head, rows, num=(), total=False):
    c = lambda i: ' class="n"' if i in num else ''
    return '<div class="tw"><table><tr>' + ''.join(f'<th{c(i)}>{h}</th>' for i, h in enumerate(head)) + '</tr>' + ''.join(f'<tr{" class=t" if total and j == len(rows) - 1 else ""}>' + ''.join(f'<td{c(i)}>{x}</td>' for i, x in enumerate(r)) + '</tr>' for j, r in enumerate(rows)) + '</table></div>'
C = lambda v: f'C${v:.2f}'
SAY = {k: D[k]['say'] for k in D['order']}; small = lambda s: f'<small>{s}</small>'
# ---------- cost: Episode 3's locked plan, 17 shots, 82.8 s ----------
TALK = [5.5, 3.9, 3.75, 2.6, 7.0, 4.4]; MOVE = [2.4, 6.5, 4.8, 6.3, 4.3, 7.3, 1.9, 5.1, 3.1, 8.5, 4.1]; CAD = 1.42
kav = sum(s * .0562 * 1.1 for s in TALK); hg = sum(math.ceil(s) * .05 for s in TALK); sd = lambda r: sum(max(4, s) * r for s in MOVE); kl = sum(max(3, s) * .084 for s in MOVE)
SND = .31 * .8 + .04 + .02   # v4 voices, sounds, Scribe v2
SAY['dark'] = 'Upgraded look (dark)'
RAW = {'ink': (sd(.0259), kav), 'rich-ink': (sd(.0259), hg), 'cheaper-annex': (sd(.0518), hg), 'annex': (kl, kav)}; RAW['dark'] = RAW['rich-ink']
def cost(k, p=1.25, m=1.25, t=1.5): a, b = RAW[k]; return [17 * .15 * p * CAD, a * m * CAD, b * t * CAD, SND * CAD]
'''COLORS: first four fixed slots of the validated dark palette'''
COL = ['#338ced', '#e76624', '#00a888', '#d28e05']; PART = ['Pictures', 'Motion', 'Talking', 'Voices, sounds, word check']
def looks():
    O = ['ink', 'rich-ink', 'dark', 'cheaper-annex', 'annex']; N = {k: SAY[k] for k in O}; T = {k: sum(cost(k)) for k in O}; mx = max(T.values())
    F = {'ink': 'today', 'rich-ink': 'up', 'dark': 'dark'}
    seg = lambda k, s: B / f'three/edit/{F[k]}/{s}.mp4' if k in F else sorted((B / f'three/edit/{"cheaper" if k == "cheaper-annex" else "annex"}/cache').glob(f'{s}_*.mp4'), key=lambda p: p.stat().st_mtime)[-1]
    PK = {'ink': 'ink', 'rich-ink': 'upgraded', 'dark': 'upgraded-dark', 'cheaper-annex': 'cheaper-annex', 'annex': 'annex'}
    WHAT = {'ink': 'Your look until 25 Dec 2026. Strong black ink shadows and simple rooms, as in the Episode 2 remake.', 'rich-ink': 'Every place is full of real, worn things, with warm light. Still clearly The Lens.', 'dark': 'The upgraded look with deep black at the edges and one warm light. Kept as a reference.', 'cheaper-annex': 'The Annex’s pictures and finish, with cheaper and steadier motion.', 'annex': 'Top tier. Made the way The Annex itself is shot and produced.'}
    g = lambda f, cls='g4': f'<div class="g {cls}">' + ''.join(f(k) for k in O) + '</div>'
    b = '<h1>The looks</h1><p class="lead">Four looks, plus a dark version of the upgraded one. The same three moments in each. Download any of them and give it to your agent.</p><br>'
    b += g(lambda k: f'<div class="card {"use" if k == USE else ""}"><h3>{N[k]}{"<span class=tag>In use now</span>" if k == USE else ""}</h3><p>{WHAT[k]}</p>{small("Saved as " + D[k]["name"]) if k == "rich-ink" else small("Not in use") if k == "dark" else ""}<div class="price">{C(T[k])}</div><span class="dim">an episode, normal redos included</span>{DL.buttons(PK[k], N[k])}</div>', 'g4 stack')
    b += '<h2 id="use">Use a look yourself</h2>' + DL.HOW
    b += '<h2 id="pictures">Pictures</h2><p class="dim">Click a picture to enlarge it, then use the arrow keys to flip between looks. Cheaper Annex and Annex share the same pictures, so only their motion and talking differ. These are the raw paintings, before the color grade.</p>'
    for s, t in (('walk', 'Walking at night'), ('kitchen', 'In the kitchen'), ('speaking', 'Speaking')): b += f'<h3>{t}</h3>' + g(lambda k: fig(shot(HERE / 'rich-ink/samples/dark' / f'{s}.jpg' if k == 'dark' else HERE / k / f'samples/{s}.jpg', N[k]), N[k], '', k == USE))
    b += '<h2 id="motion">Motion</h2><p class="dim">Finished clips. The Annex pair have its slower speed, color grade, rain and grain.</p>'
    MM = {'dark': 'Seedance 1.5 Pro, 720p', 'ink': 'Seedance 1.5 Pro, 720p', 'rich-ink': 'Seedance 1.5 Pro, 720p', 'cheaper-annex': 'Seedance 1.5 Pro, 1080p', 'annex': 'Kling v3 Standard'}; TM = {'dark': 'HeyGen', 'ink': 'Kling Avatar', 'rich-ink': 'HeyGen', 'cheaper-annex': 'HeyGen', 'annex': 'Kling Avatar'}
    for s, t in (('walk', 'Walking at night'), ('mug', 'In the kitchen')): b += f'<section><h3>{t}</h3><button class="play">Play all five together</button>' + g(lambda k: fig(vid(clip(seg(k, s)), N[k]), N[k], small(MM[k]), k == USE)) + '</section>'
    au = {}
    for k in O:   # finished picture with the spoken line under it
        o = TMP / f'talk_{k}.mp4'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(seg(k, 'speak')), '-i', str(B / 'refs/talk_v4speak_now.wav'), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', str(o)], check=True); au[k] = o
    b += '<h2 id="talking">Talking, with sound</h2><p class="dim">This step makes the mouth move with the recorded line. All five speak the same line in the same voice, so watch the lips, the hands and the face.</p><section><button class="play">Play all five together</button>' + g(lambda k: fig(vid(clip(au[k], audio=True), N[k]), N[k], small(TM[k]), k == USE)) + '</section>'
    b += '<h2 id="voice">Voice</h2><p class="dim">Voices are the same in every look. <b>Decided:</b> Fox stays on V3, and every other character uses V4. The combined version, V4’s way of speaking with V3’s sound, is kept as a reference in case you ever want to switch. All are set to the same loudness.</p><div class="g g2">'
    V = B / 'three/voice'
    PICK = {'f6': 'v3talk0__t2', 'v4': 'v3talk0__t2', 'f5': 'v3talk5__t2'}
    for l, t in (('f6', 'Fox: “Let him look. Allah told him to. What are you scared of?”'), ('v4', 'Fox, inner voice: “When will you open yours?”'), ('f5', 'Fox: “He says, Won’t they think carefully about the Qur’an?…”')):
        row = lambda n, no, p: f'<div><b>{n}</b>{small(no)}{aud(sound(p))}</div>'
        b += f'<div class="card"><p>{t}</p><div class="g g2">' + row('V3 · In use for Fox', 'The sound you love', B / f'setA/voice/{l}__v3__t1.mp3') + row('V4 · New voice', 'More human, but higher', B / f'setA/voice/{l}__v4__t2.mp3') + row('V3 + V4 combined', 'Kept as a reference. Not in use', V / f'{l}__swap__t2.wav') + '</div></div>'
    b += f'<div class="card"><p>Tariq: “My son stopped praying. He listens to you. Talk to him.”</p><div class="g g2">' + row('V3 · Before', 'Used in your episodes so far', B / 'setA/voice/t3__v3__t1.mp3') + row('V4 · In use for characters', 'Everyone except Fox', B / 'setA/voice/t3__v4__t1.mp3') + '</div></div>'
    b += '</div><h2 id="cost">What an episode costs</h2><p class="dim">For 17 shots and 83 seconds, with normal redos: one extra picture and motion clip in four, one extra talking clip in two.</p><div class="key">' + ''.join(f'<span style="--c:{c}">{p}</span>' for c, p in zip(COL, PART)) + '</div>'
    for k in O: b += f'<div class="bar"><span>{N[k]}</span><div class="r">' + ''.join(f'<i style="width:{v / mx * 100:.2f}%;background:{c}" data-t="{p}: {C(v)}"></i>' for v, c, p in zip(cost(k), COL, PART)) + f'</div><b>{C(T[k])}</b></div>'
    b += '<br>' + table(['', *N.values()], [[p, *[C(cost(k)[i]) for k in O]] for i, p in enumerate(PART)] + [['Whole episode', *[C(T[k]) for k in O]]], (1, 2, 3, 4, 5), True)
    b += '<h3>With more or fewer redos</h3>' + table(['', *N.values()], [['No redos at all', *[C(sum(cost(k, 1, 1, 1))) for k in O]], ['Normal redos', *[C(T[k]) for k in O]], ['Every shot made twice', *[C(sum(cost(k, 2, 2, 2))) for k in O]], ['Eight episodes a month, normal redos (fal.ai credits)', *[f'US${8 * T[k] / CAD:.0f}' for k in O]]], (1, 2, 3, 4, 5))
    b += '<p class="dim">These are estimates from tested prices, not from finished episodes. Across Episodes 1 to 5, the clips paid for cost 2.3 times the clips used on average, so a hard episode can cost more.</p>'
    b += '<h2 id="made">How each one is made</h2>' + table(['', *N.values()], [['Pictures', 'Nano Banana Pro, simple rooms', 'Nano Banana Pro, plus 8 to 10 real things in every place', 'Same, plus words for deep black and one warm light', 'Nano Banana Pro, The Annex’s own style words', 'Same as Cheaper Annex'], ['Motion', *[MM[k] for k in O]], ['Talking', *[TM[k] for k in O]], ['Finish', 'No color grade or grain', 'No color grade or grain', 'No color grade or grain', 'Annex grade, rain, grain, slower clips', 'Same as Cheaper Annex'], ['Watch out for', 'Kling Avatar’s fake captions, cleaned free', 'An odd hand from HeyGen now and then, which means a remake', 'Going too dark for a phone. Check each picture small', 'The night grade is dark on a phone', 'Kling can shrink a walking man and loosen his shadow']])
    b += '<h2 id="switch">How to switch</h2><p>Say: <b>“Switch to the Ink look.”</b> Or cheaper Annex, or Annex. The upgraded look is in use now. The Ink look is the one you had before, and you can call it back any time. The agent reads that look’s recipe in the <b>looks</b> folder, which holds the exact models, settings, wording and samples.</p><p>Fox’s design, his hidden face and his inner-voice look stay the same in every look. <b>Not tested yet</b> in the three richer looks: Fox speaking, and his inner-voice look.</p>'
    page(HERE / 'LOOKS.html', 'The looks', [('use', 'Use a look'), ('pictures', 'Pictures'), ('motion', 'Motion'), ('talking', 'Talking'), ('voice', 'Voice'), ('cost', 'Cost'), ('made', 'How each is made'), ('switch', 'How to switch')], b); return T
def benchmark():
    c = lambda u, d=2: f'C${u * CAD:.{d}f}'
    P_ = lambda s, k, t=1, S='A': next(p for p in (B / f'set{S}/pictures').glob(f'{s}__{k}__t{t}.*') if p.suffix != '.json'); M = lambda s, k, t=1, S='A': B / f'set{S}/motion/{s}__{k}__t{t}.mp4'; K = lambda s, k, t=1, S='A': B / f'set{S}/talk/{s}__{k}__t{t}.mp4'
    LK = {'nbpro': 'Upgraded look, and the other three', 'sd15': 'Upgraded look, and Ink', 'kling3': 'Annex (top tier)', 'klingav': 'Ink look, and Annex', 'heygen': 'Upgraded look, and Cheaper Annex'}
    cnt = collections.defaultdict(collections.Counter)
    for r in csv.DictReader((B / 'RESULTS.csv').open()): cnt[r['set'], r['job'], r['model_key']][r['verdict']] += 1
    def score(job, L):
        rows = []
        for k, n, pr, note in L:
            a = cnt['A', job, k]; j = a['PASS'] + a['REJECT'] + a['SPLIT']; rows.append([f'<b>{LK[k]}</b>' if k in LK else '<span class="dim">Tested only</span>', n, pr, f"{a['PASS']} of {j}", note])
        return table(['Which look uses it', 'Model', 'Price', 'Passed blind', 'What we saw'], rows)
    b = '<h1>The model benchmark</h1><p class="lead">Which fal.ai models make an episode best for the money. Tested 25 December 2026 on the same shots, with the same wording for every model.</p>'
    b += '<p><b>How to read this page:</b> the gold “In use now” label marks what the upgraded look uses, which is the look in use. “Tested only” means none of your four looks uses it.</p>'
    b += '<h3>What came out of it</h3>' + table(['Job', 'Used before the test', 'Decision or advice', 'Status'], [
        ['Pictures', 'Nano Banana Pro', '<b>Keep it.</b> GPT Image is cheaper, but you judged the saving too small to risk quality', 'Decided'],
        ['Motion', 'Seedance 1.5 Pro, 720p', '<b>Keep it.</b> The cheapest that did the walk and the handover well', 'Advice, no change'],
        ['Talking', 'Kling Avatar', '<b>HeyGen,</b> with Kling Avatar as the backup. No fake captions, and you like the mouth. A bad hand means a remake', 'Decided, with the upgraded look'],
        ['Voices', 'ElevenLabs v3', '<b>Fox stays on v3. Everyone else moves to v4</b>', 'Decided'],
        ['Sound effects', 'Sound Effects v2', '<b>Pick by ear, v2 or v3.</b> Same price', 'Waiting for your ear'],
        ['Word check', 'ElevenLabs’ older tool', '<b>Scribe v2.</b> About C$0.18 less an episode', 'Advice']])
    b += '<p class="dim">Clips and pictures that fell below today’s quality are counted in the tables but not shown, as you asked. The models used before the test, and The Annex’s, are always shown.</p>'
    NB, GP, MU = 'Nano Banana Pro', 'GPT Image 2.6 Flare', 'Muse Image 2'
    A = {'reach': ('Reaching for the shelf', (1, 2), 2), 'pass': ('Handing over the book', (1, 1), 1), 'tariq': ('Tariq at the table', (1, 1), 1), 'foxstand': ('Fox in the kitchen', (1, 2), None), 'unwrap': ('Opening the cloth', (1, 2), None), 'street': ('Walking in the rain', (1, 2), 1)}
    b += '<h2 id="pictures">Pictures</h2><p><b>Read this first:</b> Nano Banana Pro looks weak here because of how I tested it. I gave every model a rough 3D sketch to follow, and it handled that badly. Without the sketch it did very well, as the four looks page shows.</p>'
    for s, (t, (n, g), m) in A.items():
        b += f'<h3>{t}</h3><div class="g g3 scroll">' + fig(shot(P_(s, 'nbpro', n), 'Upgraded look', 760), 'Upgraded look', 'The other three looks use the same tool' + small(NB) + f'{c(.15)} a picture' + ('. A face showed here, so I blacked it out' if s in ('reach', 'pass', 'foxstand') else ''), True) + fig(shot(P_(s, 'gpt26', g), 'Cheaper option you turned down', 760), 'Cheaper option you turned down', small(GP) + f'{c(.0633)} a picture') + (fig(shot(P_(s, 'muse2', m), 'Cheapest option', 760), 'Cheapest option', small(MU) + f'{c(.01, 3)} a picture. Tested only') if m else fig('<div class="none">Below today’s quality,<br>so it is left out</div>', 'Cheapest option', small(MU))) + '</div>'
    b += '<h3>Every picture model tested</h3>' + score('pictures', [('nbpro', NB, c(.15), 'Struggled with the 3D sketch. Strong without it'), ('gpt26', GP, c(.0633), 'Most reliable here. Darker, softer ink'), ('muse2', MU, c(.01, 3), 'Good at times; bad hands and a stray arm at others'), ('flux31fast', 'Flux 3.1 Fast', c(.04), 'Often copied the reference picture'), ('flux31', 'Flux 3.1', c(.06), 'Ignored the layout, repeated objects'), ('kling4', 'Kling v4 image', c(.07), 'Noses showed'), ('nb3_1k', 'Nano Banana 3, 1K', c(.055), 'Flat and pale, faces showed'), ('nb3', 'Nano Banana 3, 2K', c(.07), 'Nose showed, no beard'), ('nb2_1k', 'Nano Banana 2, 1K', c(.08), 'Lit nose and forehead'), ('seedream55', 'Seedream 5.5', c(.0885), 'Nose lines showed'), ('qwen3', 'Qwen Image 3', c(.075), 'Face lit, copied the reference')])
    SD, H3, KL = 'Seedance 1.5 Pro, 720p', 'H3 Max Turbo, 768p', 'Kling v3 Standard'; WHO = {SD: 'Upgraded look', H3: 'Tested only', KL: 'Annex (top tier)'}; q = lambda p, n, note, use=False, cut=None: fig(vid(clip(p, 540, cut=cut), WHO[n]), WHO[n], ('The Ink look uses the same tool' if n == SD else '') + small(n) + note, use)
    b += '<h2 id="motion">Motion</h2><p class="dim">Every clip in a row starts from the same picture. The Cheaper Annex look uses the same tool as Upgraded and Ink, in higher quality.</p>'
    for t, s, x, cut in (('Handing over the book', 'pass', (2, 2, 1), None), ('Walking in the rain', 'street', (1, 1, 1), None), ('Reaching for the shelf (first 2.6 seconds)', 'reach', (1, 1, 1), 2.6)):
        b += f'<section><h3>{t}</h3><button class="play">Play together</button><div class="g g3 scroll">' + q(M(s, 'sd15', x[0]), SD, f'{c(.1296)} for 5 seconds', True, cut) + q(M(s, 'h3turbo', x[1]), H3, f'{c(.2)} for 5 seconds', cut=cut) + q(M(s, 'kling3', x[2]), KL, f'{c(.42)} for 5 seconds', cut=cut) + '</div></section>'
    b += '<p class="dim">After about 3 seconds every model turned the reaching man side-on, so his profile showed.</p><h3>Every motion model tested</h3>' + score('motion', [('sd15', SD, c(.1296) + ' for 5 s', 'Clean walk and handover, twice each'), ('h3turbo', H3, c(.2) + ' for 5 s', 'As good as Seedance on the same shots'), ('sd1fast', 'Seedance 1 Pro Fast', c(.108) + ' for 5 s', 'Easier shots only. The coat changed in both walks'), ('kling3', KL, c(.42) + ' for 5 s', 'Added objects, lost the camera follow'), ('mischief2', 'Mischief 2', c(.1) + ' for 5 s', 'Pushed in too far, changed clothes'), ('omni', 'Gemini Omni Flash', c(.42) + ' for 5 s', 'Hands and book jumped'), ('veolite', 'Veo 3.1 Lite', c(.18) + ' a clip', 'Lost the book and hands'), ('groklite', 'Grok Imagine Lite', c(.17) + ' for 5 s', 'Turned to face us')])
    KA, HG = 'Kling Avatar', 'HeyGen'
    b += '<h2 id="talking">Talking, with sound</h2><p class="dim">These use the older v3 voice. Kling’s fake captions are left in here so you can see them. In an episode we clean them off for free.</p>'
    for t, s, x in (('Fox, short line', 'fox', (1, 1)), ('Tariq', 'tariq', (2, 2)), ('Fox, longer line', 'foxlong', (1, 1))):
        b += f'<section><h3>{t}</h3><button class="play">Play together</button><div class="g g2 pair">' + ''.join(fig(vid(clip(K(s, k, i), 540, True), {'klingav': 'Ink look', 'heygen': 'Upgraded look'}[k]), {'klingav': 'Ink look', 'heygen': 'Upgraded look'}[k], {'klingav': 'Annex uses the same tool', 'heygen': 'Cheaper Annex uses the same tool'}[k] + small(n) + no, us) for k, n, no, i, us in (('klingav', KA, c(.0562) + ' a second', x[0], False), ('heygen', HG, c(.05) + ' a second', x[1], True))) + '</div></section>'
    b += '<h3>Every talking model tested</h3>' + score('talk', [('klingav', KA, c(.0562) + ' a second', 'Fake captions in all four; cleaned free in the edit'), ('heygen', HG, c(.05) + ' a second', 'No captions. One bad hand. Subtle mouth'), ('h3turbo', 'H3 Max Turbo, 768p', c(.04) + ' a second', 'Mixed results'), ('h3turbo480', 'H3 Max Turbo, 480p', c(.025) + ' a second', 'Lower sharpness than today'), ('ltx', 'LTX 2.3', c(.029) + ' a second', 'Both rejected')]) + '<p class="dim">OmniHuman 1.5 (C$0.23 a second) was tried once on the richer picture and showed the whole face, so it was rejected.</p>'
    b += '<h2 id="sound">Voices and sound effects</h2><p class="dim">All are set to the same loudness here. In the raw files, v4 is quieter than v3.</p><h3>Voices</h3><div class="g g2">'
    L = {'f5': 'Fox: “Allah doesn’t say, it just is…”', 'f6': 'Fox: “Let him look…”', 'v1': 'Fox, inner voice: “Nothing, he says.”', 'v4': 'Fox, inner voice: “When will you open yours?”', 't3': 'Tariq: “My son stopped praying…”', 't5': 'Tariq: “I was born Muslim…”'}
    for l, t in L.items(): b += f'<div class="card"><p>{t}</p>' + ''.join(f'<div><b>{no}</b>{small(n)}{aud(sound(B / f"setA/voice/{l}__{k}__t1.mp3"))}</div>' for k, n, no in (('v3', 'ElevenLabs v3', 'V3 · Used for Fox'), ('v4', 'ElevenLabs v4', 'V4 · Used for everyone else'), ('v4turbo', 'ElevenLabs v4 Turbo', 'V4 Turbo · Cheapest, tested only'))) + '</div>'
    b += '</div><h3>Sound effects</h3><div class="g g3">'
    for l, t in (('knock', 'Knock on a wooden door'), ('unwrap', 'String and cloth opening'), ('rain', 'Rain on the kitchen window')): b += f'<div class="card"><p>{t}</p>' + ''.join(f'<div><b>{no}</b>{small(n)}{aud(sound(next(p for p in (B / "setA/sfx").glob(f"{l}__{k}__t1.*") if p.suffix != ".json")))}</div>' for k, n, no in (('v2', 'Sound Effects v2', 'In use today'), ('v3', 'Sound Effects v3', 'Newer, same price'), ('sonilo', 'Sonilo', 'Slightly cheaper'))) + '</div>'
    b += '</div><h2 id="trust">How far to trust this</h2><p>Reviewers scored shuffled, unnamed results. They saw still frames, not playing video, so flicker and lip match need your eye. Most models got only a few tries, and some just one. “Passed” leaves out split votes.</p><p>The first study cost about C$35. The four looks that came after cost about C$13 more. Every result, including the rejected ones, is kept in <b>experiments/model-benchmark</b> as the baseline for the next test.</p>'
    page(B / 'BENCHMARK.html', 'The model benchmark', [('pictures', 'Pictures'), ('motion', 'Motion'), ('talking', 'Talking'), ('sound', 'Voices and sounds'), ('trust', 'How far to trust this')], b)
if __name__ == '__main__':
    w = sys.argv[1:] or ['looks', 'benchmark']
    if 'looks' in w: print({k: round(v, 2) for k, v in looks().items()})
    if 'benchmark' in w: benchmark()
