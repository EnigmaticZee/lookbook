"""Fox's old depth with v4's delivery (creator, 25 Dec 2026)."""
import bench, subprocess
from pathlib import Path
from voice_tone import tone
O=Path('three/voice'); O.mkdir(parents=True,exist_ok=True); V4='elevenlabs/tts/eleven-v4'; VC='fal-ai/elevenlabs/voice-changer'
bench.P[VC]=lambda b:.3
L={'f6':('dry, unhurried, across a table','Let him look. الله told him to. What are you scared of?'),
   'f5':('quiet, serious, unhurried',"الله doesn't say, it just is. He says, Won't they think carefully about the قرآن? If it came from anyone but الله, they would find many contradictions in it."),
   'v4':('flat, dry, quiet, close to the mic','When will you open yours?')}
DEEP='deep low chest voice, gravelly, masculine'
def tts(l,k,tag,sim,st,t): bench.go(V4,{'text':f'[{tag}] {L[l][1]}','voice':'Chris','stability':st,'similarity_boost':sim,'output_format':'mp3_44100_192'},O,f'{l}__{k}__t{t}')
J=[]
for l,(tag,_) in L.items():
    for t in (1,2):
        J+=[lambda l=l,tag=tag,t=t:tts(l,'sim1',tag,1.,.5,t), lambda l=l,tag=tag,t=t:tts(l,'deep',f'{DEEP}, {tag}',1.,.5,t), lambda l=l,tag=tag,t=t:tts(l,'deepsteady',f'{DEEP}, {tag}',1.,.9,t)]
J.append(lambda: bench.go(VC,{'audio_url':bench.url('setA/voice/f6__v4__t1.mp3'),'voice':'Chris','similarity_boost':1.,'output_format':'mp3_44100_192'},O,'f6__changer__t1'))
if __name__=='__main__':
    bench.many(J)
    for l in L:
        for s,n in ((-2,'low2'),(-3,'low3')):
            r=2**(s/12); subprocess.run(['ffmpeg','-v','error','-y','-i',f'setA/voice/{l}__v4__t1.mp3','-af',f'asetrate={44100*r:.0f},aresample=44100,atempo={1/r:.5f}','-b:a','192k',str(O/f'{l}__{n}__t1.mp3')],check=True)
    for l in L:
        for p in [Path(f'setA/voice/{l}__v3__t{t}.mp3') for t in (1,2)]+[Path(f'setA/voice/{l}__v4__t{t}.mp3') for t in (1,2)]+sorted(O.glob(l+'__*.mp3')): print(p.stem.ljust(22),{k:float(v) for k,v in tone(p).items()})
