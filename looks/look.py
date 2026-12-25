"""The four production looks, by name. Free: nothing here calls fal.ai. It only builds the exact request for a look.

  python3 looks/look.py                     list the looks and the one in use
  python3 looks/look.py show "rich ink"     models, settings, wording, cost
  python3 looks/look.py switch "rich ink"   make it the look in use (only when the creator says so)
  python3 looks/look.py check               test every recipe against the real calls it was saved from

In an episode script:
  import sys; sys.path.insert(0, '<project>/looks'); import look
  L = look.get()                            # the look in use, or look.get('annex')
  model, body = L.picture('Picture: ...', refs=[url], things='...')     then studio.run(model, body, ...)
  model, body = L.motion('The man ...', start=url, seconds=5)
  model, body = L.talk('He lifts one hand ...', image=url, audio=url)
  model, body = L.voice('[dry, quiet] ...', 'Chris')
"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / 'looks.json').read_text())
NAMES = {'ink': 'ink', 'rich ink': 'rich-ink', 'rich-ink': 'rich-ink', 'cheaper annex': 'cheaper-annex', 'cheaper-annex': 'cheaper-annex', 'annex': 'annex', 'the annex': 'annex',
         'upgraded': 'rich-ink', 'upgraded look': 'rich-ink', 'upgraded current look': 'rich-ink', 'ink look': 'ink', 'annex top tier': 'annex', 'annex (top tier)': 'annex', 'top tier': 'annex', 'top tier annex': 'annex'}   # the creator's own words lead
def key(n):
    if n.lower().strip() in ('current', 'current look', 'the current look'): return active()   # whichever look is in use
    k = NAMES.get(n.lower().strip())
    if not k: raise SystemExit(f'No look called "{n}". Use: ink, rich ink, cheaper annex, annex')
    return k
def active(): return (HERE / 'IN USE.txt').read_text().split()[0]
class Look:
    def __init__(s, k): s.key = k; s.d = DATA[k]
    def picture(s, scene, refs=(), things='', faces=True, dark=False):
        """scene: what is in the picture. things: the real objects in this place (every look except Ink needs them).
        dark: the upgraded look kept dark, for The Lens (creator, 25 Dec 2026)."""
        p = s.d['picture']
        if p['needs_things'] and not things: raise ValueError(f"The {s.d['name']} look needs things=: 8 to 10 real, worn objects in this place")
        t = p['head'] + scene.strip() + (' ' + p['things'].replace('{things}', things.strip().rstrip('.')) if things and p['things'] else '') + (DATA['face_rule'] if faces else '') + p['tail']
        if dark:
            for a, c in DATA['dark'].items():
                if a not in t: raise ValueError('dark= is only for the upgraded look')
                t = t.replace(a, c)
        b = {'prompt': t, 'num_images': 1, 'aspect_ratio': '9:16', 'resolution': '2K', 'output_format': 'png'}
        if refs: b['image_urls'] = list(refs)
        return (p['model_with_refs'] if refs else p['model_text_only']), b
    def motion(s, action, start, seconds=5, end=None, locked=True):
        """action: ONE small action. locked: camera still. end: the same picture again holds a head or camera still."""
        m = s.d['motion']; b = {'prompt': m['head'] + ((m['locked'] if locked else '') + action.strip() + ' ' + m['tail']).strip()} | m['settings']
        b[m['start_field']] = start; b['duration'] = str(max(m['min_seconds'], round(seconds)))
        if end: b['end_image_url'] = end
        if 'camera_fixed' in b: b['camera_fixed'] = bool(locked and m['locked'])
        return m['model'], b
    def talk(s, action, image, audio):
        t = s.d['talk']; return t['model'], {'image_url': image, 'audio_url': audio, t['prompt_field']: t['head'] + action.strip() + t['tail']} | t['settings']
    def voice(s, text, voice):
        v = s.d['voice']; m = v['fox_model'] if voice == 'Chris' else v['model']   # Fox (Chris) stays on v3; everyone else is v4 (creator, 25 Dec 2026)
        return m, {'text': text, 'voice': voice} | v['settings']
def get(n=None): return Look(key(n) if n else active())
def show(k):
    d = DATA[k]; print(f"\n{d['name'].upper()}  about C${d['cost_cad']:.2f} an episode\n{d['what']}\n")
    for j in ('picture', 'motion', 'talk', 'voice'): print(f"  {j:8s} {d[j].get('model') or d[j]['model_with_refs']}")
    print(f"  finish   {d['finish']}\n  recipe   looks/{k}/RECIPE.md")
def check():
    """Rebuild one real picture, motion, talking and voice call per look and compare with what was really sent."""
    bad = 0
    for k in DATA['order']:
        L = Look(k)
        for f in sorted((HERE / k / 'real calls').glob('*.json')):
            r = json.loads(f.read_text()); q = r['request']; kind = f.stem.split(' ')[0]; P = q.get('prompt') or q.get('motion_prompt') or ''
            if kind == 'picture': m, b = L.picture('x', refs=['u'] if 'image_urls' in q else (), things='y')
            elif kind == 'motion': m, b = L.motion('x', 'u', int(q['duration']), 'u' if 'end_image_url' in q else None, q.get('camera_fixed', True))
            elif kind == 'talk': m, b = L.talk('x', 'u', 'u')
            else: m, b = L.voice('x', q['voice'])
            skip = {'prompt', 'motion_prompt', 'text', 'voice', 'image_urls', 'image_url', 'start_image_url', 'end_image_url', 'audio_url'}
            a1, a2 = {x: v for x, v in q.items() if x not in skip}, {x: v for x, v in b.items() if x not in skip}
            head = {'picture': L.d['picture']['head'], 'motion': L.d['motion']['head']}.get(kind, '')
            if a2.get('negative_prompt', '').startswith(a1.get('negative_prompt', '-')): a1['negative_prompt'] = a2['negative_prompt']   # a few words were added after the first clip
            ok = m == r['model'] and a1 == a2 and set(q) == set(b) and P.startswith(head); bad += not ok
            print('ok  ' if ok else 'DIFF', k, f.stem, '' if ok else (m, r['model'], a1, a2, set(q) ^ set(b)))
    print('all recipes match the real calls' if not bad else f'{bad} differ'); return bad
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        for k in DATA['order']: print(('-> ' if k == active() else '   ') + f"{DATA[k]['say']:17s} {DATA[k]['name']:14s} C${DATA[k]['cost_cad']:.2f}  {DATA[k]['what']}")
    elif a[0] == 'show': show(key(' '.join(a[1:])) if a[1:] else active())
    elif a[0] == 'switch': k = key(' '.join(a[1:])); (HERE / 'IN USE.txt').write_text(k + '\n'); print('Look in use:', DATA[k]['name'])
    elif a[0] == 'check': sys.exit(check())
