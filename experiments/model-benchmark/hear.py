"""Word check, one take at a time, saved. python3 hear.py takes..."""
import sys, json, bench
from pathlib import Path
R={}
def one(p):
    p=Path(p); bench.go('fal-ai/elevenlabs/speech-to-text/scribe-v2',{'audio_url':bench.url(str(p)),'language_code':'eng','tag_audio_events':True},'three/voice/words',p.stem+'_words',seconds=12); r=bench._tl.r
    Path(f'three/voice/words/{p.stem}.json').write_text(json.dumps(r,ensure_ascii=False,indent=1)); R[p.stem]=(r.get('text'),[(w['text'],w['start'],w['end']) for w in r.get('words',[]) if w['type']=='word'])
bench.many([lambda p=p: one(p) for p in sys.argv[1:]],9)
for k in sorted(R): W=R[k][1]; print(k.ljust(18),R[k][0],'| gaps',[round(b[1]-a[2],1) for a,b in zip(W,W[1:]) if b[1]-a[2]>.5])
