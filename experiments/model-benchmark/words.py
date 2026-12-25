"""Word check of all voice takes with Scribe v2 (one joined file), plus length, so cut-off takes show."""
from bench import *; import subprocess
F=sorted(Path('setA/voice').glob('*.mp3')); D=[float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f])) for f in F]
g=''.join(f'[{i}]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur=1.2[a{i}];' for i in range(len(F)))+''.join(f'[a{i}]' for i in range(len(F)))+f'concat=n={len(F)}:v=0:a=1'
subprocess.run(['ffmpeg','-v','error','-y',*sum((['-i',str(f)] for f in F),[]),'-filter_complex',g,'review/all_voices.mp3'],check=True)
go('fal-ai/elevenlabs/speech-to-text/scribe-v2',{'audio_url':studio.upload('review/all_voices.mp3'),'language_code':'eng'},'setA/voice','wordcheck',seconds=sum(D)+1.2*len(F))
W=[w for w in _tl.r['words'] if w['type']=='word'] if hasattr(_tl:=__import__('bench')._tl,'r') else []
t=0
for f,d in zip(F,D): print(f'{f.stem:18s}{d:5.1f}s',' '.join(w['text'] for w in W if t-.3<=w['start']<t+d+.3)); t+=d+1.2
