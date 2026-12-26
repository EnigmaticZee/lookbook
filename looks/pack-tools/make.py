#!/usr/bin/env python3
"""Make pictures, clips, talking shots and voices in this look, with its exact settings.
Nothing is sent and nothing is spent until you add --go. Without it you see the full request and its price.

  python3 make.py list                                          the saved requests behind the samples
  python3 make.py repeat "motion walk" [--go]                   run one of them again, exactly
  python3 make.py picture --scene "..." [--things "..."] [--who "..."] [--ref face.png --ref coat.png] [--layout rough.png] [--indoor] [--show-faces]
  python3 make.py motion  --start picture.png --action "..." --seconds 5 [--moving] [--quality 1080p] [--end picture.png]
  python3 make.py talk    --start picture.png --audio line.mp3 --action "..."
  python3 make.py voice   --text "[quiet] ..." [--voice Bill]
Add --out NAME to name the file, and --go to send it. Then finish clips with finish.py.
Needs: pip install fal-client, and your own fal.ai key in the FAL_KEY environment variable."""
import argparse, json, math, sys, urllib.request
from pathlib import Path
H = Path(__file__).resolve().parent; S = json.loads((H / 'settings.json').read_text()); FILES = {'image_url', 'start_image_url', 'end_image_url', 'audio_url', 'image_urls'}
def end(t): t = t.strip(); return t if t[-1:] in '.!?' else t + '.'
def job(k):
    if k not in S: sys.exit(f'{k} was not part of this look. It has: ' + ', '.join(x for x in ('picture', 'motion', 'talk', 'voice') if x in S))
    return S[k]
def picture(a):
    p = job('picture')
    if p.get('needs_things') and not a.things: sys.exit('This look needs --things: 8 to 10 real, worn objects that belong in this place.')
    if p.get('needs_ref') and not a.ref: sys.exit('This look redraws an existing picture. Give it with --ref.')
    for x, k in (('who', 'who'), ('indoor', 'indoor'), ('layout', 'layout')):
        if getattr(a, x) and not p.get(k): sys.exit(f'This look has no --{x}. ' + ('Describe the person in --scene.' if x == 'who' else 'Describe it in --scene.'))
    if a.ref and p.get('who') and not a.who: sys.exit('Add --who: a few words on the person in your --ref pictures, so the look knows what they are for.')
    who = (p['who'].replace('{who}', a.who.strip().rstrip('.')) if a.ref else 'The person: ' + end(a.who) + ' ') if a.who else ''
    t = (p['layout'] if a.layout else '') + p['template'].replace('{who}', who).replace('{scene}', end(a.scene))
    t = t.replace('{things}', p.get('things', '').replace('{things}', a.things.strip().rstrip('.')) if a.things else '').replace('{faces}', '' if a.show_faces else p.get('faces', ''))
    for x, y in p.get('indoor', {}).items() if a.indoor else (): t = t.replace(x, y)
    refs = ([a.layout] if a.layout else []) + a.ref + ([p['style_ref']] if p.get('style_ref') else []); b = {'prompt': t} | p['settings']
    if refs: b['image_urls'] = refs
    return p['model_with_refs'] if refs else p['model_text_only'], b
def motion(a):
    m = job('motion'); q = a.quality or m['default']
    if q not in m['quality']: sys.exit('--quality can be: ' + ', '.join(m['quality']))
    q = m['quality'][q]; b = {'prompt': (m['moving'] if a.moving else m['locked']).replace('{action}', end(a.action)).strip()} | q['settings']
    b[q['start_field']] = a.start; b['duration'] = str(max(q['min_seconds'], round(a.seconds)))
    if a.end: b['end_image_url'] = a.end
    if 'camera_fixed' in b and not q.get('keep_camera'): b['camera_fixed'] = not a.moving
    return q['model'], b
def talk(a): t = job('talk'); return t['model'], {'image_url': a.start, 'audio_url': a.audio, t['prompt_field']: t['template'].replace('{action}', a.action.strip())} | t['settings']
def voice(a): v = job('voice'); n = a.voice or v['default_voice']; return v['models'].get(n, v['models']['*']), {'text': a.text, 'voice': n} | v['settings']
def seconds(p):
    import subprocess
    try: return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout)
    except Exception: return None
def price(model, b):
    r = S['prices_usd'].get(model + (' ' + b['resolution'] if model + ' ' + b.get('resolution', '') in S['prices_usd'] else ''))
    if not r: return 'price not known, check the model page on fal.ai'
    if r['per'] == 'picture': n = 1
    elif r['per'] == 'second' and 'duration' in b: n = float(b['duration'])
    elif r['per'] == 'second': n = seconds(local(b['audio_url'])); n = n and math.ceil(n)
    else: return f"about US${r['usd']} per {r['per']}"
    return f"about US${r['usd'] * n:.2f} (C${r['usd'] * n * 1.42:.2f})" if n else f"US${r['usd']} a second of sound"
def local(f): return f if Path(f).is_file() else H / f
def send(model, b, out):
    import fal_client
    up = lambda f: fal_client.upload_file(str(local(f))); b = {k: ([up(x) for x in v] if isinstance(v, list) else up(v)) if k in FILES else v for k, v in b.items()}
    r = fal_client.subscribe(model, arguments=b); u = (r.get('images') or [None])[0] or r.get('video') or r.get('audio') or sys.exit(f'No file came back: {r}')
    o = Path(out).with_suffix(Path(u['url'].split('?')[0]).suffix); urllib.request.urlretrieve(u['url'], o); o.with_suffix('.json').write_text(json.dumps({'model': model, 'request': b, 'result': r}, indent=1, ensure_ascii=False)); print('saved', o)
def main():
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); P.add_argument('job', choices=['list', 'repeat', 'picture', 'motion', 'talk', 'voice']); P.add_argument('name', nargs='?')
    for x in 'scene things who start end audio text voice quality out layout'.split(): P.add_argument('--' + x, default='')
    P.add_argument('--action', default=''); P.add_argument('--ref', action='append', default=[]); P.add_argument('--seconds', type=float, default=5)
    for x in 'moving indoor show-faces go'.split(): P.add_argument('--' + x, action='store_true')
    a = P.parse_args(); R = {f.stem: f for f in sorted((H / 'requests').glob('*.json'))}
    if a.job == 'list':
        for n, f in R.items(): d = json.loads(f.read_text()); print(f"{n:28s} {d['model']:58s} {price(d['model'], d['request'])}")
        return
    need = {'repeat': ['name'], 'picture': ['scene'], 'motion': ['start', 'action'], 'talk': ['start', 'audio'], 'voice': ['text']}[a.job]
    for n in need:
        if not getattr(a, n): sys.exit(f'{a.job} needs {n if n == "name" else "--" + n}')
    if a.job == 'repeat':
        if a.name not in R: sys.exit('No request called that. Run: python3 make.py list')
        d = json.loads(R[a.name].read_text()); m, b = d['model'], d['request']
    else: m, b = globals()[a.job](a)
    for f in [x for k, v in b.items() if k in FILES for x in (v if isinstance(v, list) else [v])]:
        if not Path(local(f)).is_file(): sys.exit(f'File not found: {f}')
    print(json.dumps({'model': m, 'request': b}, indent=1, ensure_ascii=False)); print('\nPrice:', price(m, b))
    if a.go: send(m, b, a.out or a.job)
    else: print('Not sent. Add --go to send it and spend this.')
if __name__ == '__main__': main()
