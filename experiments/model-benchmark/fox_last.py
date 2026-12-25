"""Last try: V4's performance with Fox's V3 sound, and V3 directed like natural talk with no breath tags."""
import bench, json
from pathlib import Path
O='three/voice'; HD='resemble-ai/chatterboxhd/speech-to-speech'; CB='fal-ai/chatterbox/speech-to-speech'; V3='fal-ai/elevenlabs/tts/eleven-v3'
bench.P[HD]=lambda b:.02; bench.P[CB]=lambda b:.015
L={'f6':"[relaxed, low, like a real conversation, a little amused] Let him look. الله TOLD him to. [softer, curious] What are you scared of?",
   'f5':"[low, natural, like a real conversation, feeling every word] الله doesn't say, it just is. He says, won't they THINK carefully about the قرآن? If it came from ANYONE but الله, they would find many contradictions in it.",
   'v4':"[low, thinking to himself, tired, honest] When will you open yours?"}
def talk(l,t,st): bench.go(V3,{'text':L[l],'voice':'Chris','stability':st,'output_format':'mp3_44100_192'},O,f'{l}__v3talk{int(st*10)}__t{t}')
R=lambda: bench.url('refs/fox_v3_sound.wav')
if __name__=='__main__':
    R(); S={(l,t):bench.url(f'setA/voice/{l}__v4__t{t}.mp3') for l in L for t in (1,2)}
    bench.many([lambda l=l,t=t: bench.go(HD,{'source_audio_url':S[l,t],'target_voice_audio_url':R(),'high_quality_audio':True},O,f'{l}__swap__t{t}') for l,t in S]
      +[lambda l=l,t=t: bench.go(CB,{'source_audio_url':S[l,t],'target_voice_audio_url':R()},O,f'{l}__swapb__t{t}') for l,t in S]
      +[lambda l=l,t=t,s=s: talk(l,t,s) for l in L for t in (1,2) for s in (0.,.5)],12)
