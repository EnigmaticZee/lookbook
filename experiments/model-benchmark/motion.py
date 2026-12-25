import sys; from bench import *
import cv2
START={'reach':'setA/pictures/reach__gpt26__t2.png','unwrap':'setA/pictures/unwrap__gpt26__t1.png','pass':'setA/pictures/pass__gpt26__t1.png','street':'setA/pictures/street__muse2__t1.png','tariq':'setA/pictures/tariq__gpt26__t1.png'}
def st(s):
    o=f'refs/start_{s}.jpg'
    if not Path(o).exists():
        p=START[s]; p=p if Path(p).exists() else str(next(q for q in Path(p).parent.glob(Path(p).stem+'.*') if q.suffix!='.json'))
        cv2.imwrite(o,cv2.resize(cv2.imread(p),(1080,1920),interpolation=cv2.INTER_AREA),[1,94])
    return url(o)
K='Keep the painted ink graphic novel style exactly. Hidden faces stay solid black shadow. No new people, no text. '
PR={'reach':K+'Steady camera, only a very slow push in. The man takes hold of the green cloth-wrapped bundle with both hands, lifts it off the shelf, and slowly brings it down to his chest. The bundle keeps its exact shape and size, stays in his hands and leaves the shelf empty. His head stays turned away from us. Hands keep five normal fingers. Smooth, natural, unhurried.',
 'unwrap':K+'Locked camera. His upper hand pulls the string loose; the bow opens and the string falls away. Then he folds back the green cloth and it opens and drops onto the table, showing a closed hardback book with a plain dark red cover with nothing written on it. The book stays closed. Hands keep five normal fingers. Smooth, natural, unhurried.',
 'pass':K+'Slow, steady camera push in. The standing man holds the red book out to the seated man. The seated man lets go of his mug, raises both hands and takes the book. The standing man lets go and lowers his hands to his sides. There is only one book, it keeps its shape, and its cover always faces us, so no page is seen. Hands keep five normal fingers. Smooth, natural, unhurried.',
 'street':K+'The camera follows slowly and smoothly behind the man at the same distance as he walks away from us along the wet pavement with natural steps, coat hem moving. The windows on the left glide past. He never turns his head. Reflections shimmer. The air is dry, no rain.',
 'tariq':K+'Locked camera. The seated man breathes quietly, his thumb slowly rubs the side of the mug, and he lowers his head a little. The lamp stays steady. Nothing else moves.'}
def body(k,s,secs,end=None):
    p,i=PR[s],st(s); e={'end_image_url':end} if end else {}
    return {
    'sd15':('fal-ai/bytedance/seedance/v1.5/pro/image-to-video',{'prompt':p,'image_url':i,'aspect_ratio':'9:16','resolution':'720p','duration':str(max(4,secs)),'camera_fixed':'ocked camera' in p,'generate_audio':False}|e),
    'sd15_480':('fal-ai/bytedance/seedance/v1.5/pro/image-to-video',{'prompt':p,'image_url':i,'aspect_ratio':'9:16','resolution':'480p','duration':str(max(4,secs)),'camera_fixed':'ocked camera' in p,'generate_audio':False}|e),
    'sd1fast':('fal-ai/bytedance/seedance/v1/pro/fast/image-to-video',{'prompt':p,'image_url':i,'aspect_ratio':'9:16','resolution':'720p','duration':str(secs),'camera_fixed':'ocked camera' in p}),
    'kling3':('fal-ai/kling-video/v3/standard/image-to-video',{'prompt':p,'start_image_url':i,'duration':str(secs),'generate_audio':False}|e),
    'veolite':('fal-ai/veo3.1/lite/image-to-video',{'prompt':p,'image_url':i,'aspect_ratio':'9:16','resolution':'720p','duration':'4s' if secs<5 else '6s','generate_audio':False}),
    'h3turbo':('minimax/h3-max-turbo/image-to-video',{'prompt':p,'image_url':i,'resolution':'768P','duration':secs,'generate_audio':False,'prompt_expansion_mode':'disabled'}|e),
    'h3turbo480':('minimax/h3-max-turbo/image-to-video',{'prompt':p,'image_url':i,'resolution':'480P','duration':secs,'generate_audio':False,'prompt_expansion_mode':'disabled'}|e),
    'mischief2':('tbc/mischief/mischief-2/image-to-video',{'prompt':p,'image_url':i,'aspect_ratio':'9:16','duration':5,'audio':False,'prompt_processing':'original'}|e),
    'omni':('google/gemini-omni-flash/v1.2/image-to-video',{'prompt':p,'image_url':i,'aspect_ratio':'9:16','resolution':'720p','duration':secs}|e),
    'groklite':('xai/grok-imagine-video/v1.5/lite/image-to-video',{'prompt':p,'image_url':i,'resolution':'720p','duration':secs,'generate_audio':False}|e)}[k]
START|={'rich_reach':'setB/pictures/reach__gpt26__t1.png','rich_pass':'setB/pictures/pass__gpt26__t1.png'}; PR|={'rich_'+s:PR[s] for s in('reach','pass')}
def jobB(k,s,secs,t=1):
    def f():
        m,b=body(k.replace('_1080',''),s,secs)
        if '1080' in k: b['resolution']='1080P' if 'h3' in k else '1080p'
        go(m,b,'setB/motion',f'{s}__{k}__t{t}',inputs={'start':START[s]},note=f'benchmark B motion {s} {k} take {t}')
    return f
def job(k,s,secs,t=1): 
    def f(): m,b=body(k,s,secs); go(m,b,'setA/motion',f'{s}__{k}__t{t}',inputs={'start':START[s]},note=f'benchmark A motion {s} {k} take {t}')
    return f
def strip(s,out,n=8,w=200,d='setA/motion',pat=None):
    import subprocess; from PIL import Image,ImageDraw
    F=sorted(Path(d).glob(f'{s}__*.mp4')); F=[f for f in F if not pat or f.stem.split('__')[1] in pat]; h=w*16//9; im=Image.new('RGB',(n*w,len(F)*(h+16))); dr=ImageDraw.Draw(im)
    for r,f in enumerate(F):
        v=cv2.VideoCapture(str(f)); N=int(v.get(7)); W,H,fps=int(v.get(3)),int(v.get(4)),v.get(5); dr.text((4,r*(h+16)+2),f'{f.stem} {W}x{H} {fps:.0f}fps {N/fps:.1f}s',fill='white')
        want={round(i*(N-1)/(n-1)):i for i in range(n)}
        for j in range(N):
            ok,a=v.read()
            if ok and j in want: im.paste(Image.fromarray(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)[:,:,::-1]),(want[j]*w,r*(h+16)+16))
    im.save(out,quality=84)
if __name__=='__main__':   # motion.py "shot" "models" secs take
    J=jobB if sys.argv[1].startswith('rich') else job
    many([J(k,s,int(sys.argv[3]),int(sys.argv[4])) for s in sys.argv[1].split(',') for k in sys.argv[2].split(',')],12)
