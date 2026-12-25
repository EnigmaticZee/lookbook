import sys,subprocess; from bench import *
import cv2,numpy as np
def crop(p,x,y,w):   # fraction of width, 9:16
    p=next(q for q in Path(p).parent.glob(Path(p).stem+'.*') if q.suffix!='.json'); a=cv2.imread(str(p)); H,W=a.shape[:2]; cw=int(w*W); ch=cw*16//9; x0,y0=int(x*W),int(y*H); return cv2.resize(a[y0:y0+ch,x0:x0+cw],(1080,1920),interpolation=cv2.INTER_LANCZOS4)
def prep(n,im,voice):
    if not Path(f'refs/talk_{n}.jpg').exists(): cv2.imwrite(f'refs/talk_{n}.jpg',im,[1,94])
    o=f'refs/talk_{n}.wav'
    if not Path(o).exists(): subprocess.run(['ffmpeg','-v','error','-y','-i',voice,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,adelay=300:all=1,apad=pad_dur=0.4','-ac','1','-ar','44100',o],check=True)
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o]))
BASE=('He speaks calmly and quietly, serious, never smiling. His face above the mouth stays in complete black shadow: no eyes, no nose. Only his lips and beard move, lips dim, dark mouth, no teeth. His body is alive: his shoulders shift a little. '
 'Hands keep five normal fingers and stay low, near the table, never near his face. Locked camera, painted ink style kept exactly. No text, no letters, no subtitles, no caption bar, no black bar. ')
EX={'fox':'The man in the coat is the one speaking. His hand by the table lifts a little and opens, palm up, on the last question, then settles. The other hand holding the red book stays still.','tariq':'His free hand lifts slightly off the table in a small tired gesture, then rests again. The other hand stays on the mug.'}
SRC={'fox':('setA/pictures/foxstand__gpt26__t1',(.18,.17,.80),'setA/voice/f6__v3__t1.mp3'),'tariq':('setA/pictures/tariq__gpt26__t1',(.10,.20,.80),'setA/voice/t3__v3__t1.mp3')}
def bodies(n,pre='refs/talk_',res='768P',size=(720,1280)):
    i,a,p=url(f'{pre}{n}.jpg'),url(f'refs/talk_{n.replace("rich_","")}.wav'),BASE+EX[n.replace('rich_','')]
    return {'klingav':('fal-ai/kling-video/ai-avatar/v2/standard',{'image_url':i,'audio_url':a,'prompt':p}),
     'h3turbo':('minimax/h3-max-turbo/image-to-video',{'prompt':p,'image_url':i,'target_audio_url':a,'resolution':res,'prompt_expansion_mode':'disabled'}),
     'h3turbo480':('minimax/h3-max-turbo/image-to-video',{'prompt':p,'image_url':i,'target_audio_url':a,'resolution':'480P','prompt_expansion_mode':'disabled'}),
     'heygen':('heygen/avatar-6/turbo/image-to-video',{'image_url':i,'audio_url':a,'motion_prompt':p,'motion_expressiveness':'less','resolution':'1080p'}),
     'ltx':('fal-ai/ltx-2.3-22b/distilled/audio-to-video',{'prompt':p,'image_url':i,'audio_url':a,'video_size':{'width':size[0],'height':size[1]},'enable_prompt_expansion':False}),
     'omni15':('fal-ai/bytedance/omnihuman/v1.5',{'image_url':i,'audio_url':a}),
     'omni2':('bytedance/omnihuman/v2',{'image_url':i,'audio_url':a,'prompt':p})}
def job(n,k,d,t=1,out='setA/talk',**kw):
    def f():
        m,b=bodies(n,**kw)[k]
        if 'h3' in k: b['duration']=round(d,2)
        go(m,b,out,f'{n}__{k}__t{t}',seconds=None if 'h3' in k else d,inputs={'line':SRC[n.replace('rich_','')][2]},note=f'benchmark talk {n} {k} take {t}')
    return f
if __name__=='__main__':
    D={n:prep(n,crop(p,*c),v) for n,(p,c,v) in SRC.items()}; print(D)
    many([job(n,k,D[n],int(sys.argv[2])) for n in D for k in sys.argv[1].split(',')],10)
