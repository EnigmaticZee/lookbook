"""V3's voice with V4's human delivery: breaths and shifts written into the line (creator, 25 Dec 2026)."""
import bench, json, re
from pathlib import Path
from voice_tone import tone
O=Path('three/voice'); V3='fal-ai/elevenlabs/tts/eleven-v3'; SC='fal-ai/elevenlabs/speech-to-text/scribe-v2'
L={'f6':"[low, dry, unhurried, across a table] Let him look. [exhales slowly] الله told him to. [quiet, breathy] What are you... scared of?",
   'f5':"[low, quiet, serious] الله doesn't say, it just is. [soft inhale] He says, [slower, breathy] Won't they think carefully about the قرآن? [breathes] If it came from anyone but الله, [firmer, low] they would find many contradictions in it.",
   'v4':"[low, breathy, very close to the mic, thinking to himself] [exhales] When will you... open yours?"}
def one(l,k,st,t):
    n=f'{l}__{k}__t{t}'; bench.go(V3,{'text':L[l],'voice':'Chris','stability':st,'output_format':'mp3_44100_192'},O,n)
    bench.go(SC,{'audio_url':bench.url(str(O/f'{n}.mp3')),'language_code':'eng'},O/'words',n,seconds=12)
if __name__=='__main__':
    bench.many([lambda l=l,k=k,s=s,t=t: one(l,k,s,t) for l in L for k,s in (('v3breath',.5),('v3free',0.)) for t in (1,2,3)],9)
    for l in L:
        for p in [Path(f'setA/voice/{l}__v3__t{t}.mp3') for t in (1,2)]+sorted(O.glob(l+'__v3*.mp3')):
            w=[q for q in (O/'words').glob(p.stem+'*')]; s=' '.join(q.read_text() for q in w); m=re.search(r'"text":\s*"((?:[^"\\]|\\.)*)"',s)
            print(p.stem.ljust(18),{k:float(v) for k,v in tone(p).items()}, m.group(1).encode().decode('unicode_escape','ignore')[:170] if m and p.parent==O else '')
