from pathlib import Path
B=Path(__file__).resolve().parents[1]; ROOT=B
FONTS=next((f.parent for d in B.parents if (d/'TheAnnex').is_dir() for f in sorted((d/'TheAnnex').rglob('IBMPlexSans.woff2'))),None)
def make(m,t):
    S=[dict(n='walk',kind='clip',src=B/f'motion/annex_walk__{m}__t1.mp4',d=5.0,speed=.8,grade='night',wx='drizzle',move=(1.0,1.03,0,0)),
       dict(n='mug',kind='clip',src=B/f'motion/annex_mug__{m}__t2.mp4',d=5.0,speed=.8,grade='day',move=(1.0,1.03,0,0)),
       dict(n='speak',kind='clip',src=B/f'talk/annex_speak__{t}.mp4',d=5.4,grade='day',move=(1.0,1.03,0,0),caps=[(.35,5.3,'My son stopped praying. He listens to you. Talk to him.','bone')])]
    x=0
    for s in S: s['t0']=x; x+=s['d']
    return S,x,{}
