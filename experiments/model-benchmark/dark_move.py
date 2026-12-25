import json, bench, dark, subprocess, cv2, numpy as np
from pathlib import Path
from PIL import Image
SD='fal-ai/bytedance/seedance/v1.5/pro/image-to-video'; HG='heygen/avatar-6/turbo/image-to-video'; O='three/pictures'
def st(n,k):
    o=f'refs/start_dark_{k}.jpg'; cv2.imwrite(o,cv2.resize(cv2.imread(f'{O}/{n}.png'),(1080,1920),interpolation=cv2.INTER_AREA),[1,95]); return bench.url(o)
req=lambda p: json.load(open(p))['request']
def walk(): r=req('three/motion/up_walk__sd15__t1.json'); r['image_url']=st('walk__dark__t1','walk'); bench.go(SD,r,'three/motion','dark_walk__sd15__t1')
def mug(): r=req('three/motion/up_mug_table__sd15__t1.json'); r['image_url']=r['end_image_url']=st('mug__dark__t1','mug'); bench.go(SD,r,'three/motion','dark_mug__sd15__t1')
def speak():
    m,b=dark.L.picture(dark.K+'Make this much darker. The old man sits facing us with both hands on the mug. The only light is a small tight warm pool from the hanging lamp on his cap, shoulders, hands, beard, the mug and the middle of the table. The walls are no longer lit: they fall off quickly into deep teal-black shadow, and the pans, stove, shelf and windows are only just readable by thin warm and teal rim light. Outside the windows night rain falls in dim teal. The corners and the outer third of the picture on every side are solid black ink. Above his beard his face is solid black, mouth closed.',[bench.url(f'{O}/speak__dark__t1.png')],dark.S['speak'][1],dark=True)
    bench.go(m,b,O,'speak__dark__t2')
    r=req('three/talk/v4speak_rich__heygen__t1.json'); r['image_url']=st('speak__dark__t2','speak'); bench.go(HG,r,'three/talk','v4speak_dark__heygen__t1',seconds=6)
if __name__=='__main__':
    bench.many([walk,mug,speak],3); R=[]
    for f,q in (('three/motion/dark_walk__sd15__t1',(.3,.12,.7,.35)),('three/motion/dark_mug__sd15__t1',(0,.18,.42,.56)),('three/talk/v4speak_dark__heygen__t1',(.3,.25,.7,.6))):
        v=cv2.VideoCapture(f+'.mp4'); F=[]
        while True:
            ok,a=v.read()
            if not ok: break
            F.append(a)
        H,W=F[0].shape[:2]; k=[int(len(F)*x) for x in (.04,.25,.45,.65,.82,.97)]; print(f,W,H,len(F))
        R+=[np.hstack([cv2.resize(F[i],(270,480)) for i in k]),np.hstack([cv2.resize(F[i][int(q[1]*H):int(q[3]*H),int(q[0]*W):int(q[2]*W)],(270,270)) for i in k])]
    cv2.imwrite('/tmp/dm.jpg',np.vstack(R))
    Image.open(f'{O}/speak__dark__t2.png').convert('RGB').resize((600,1067)).save('/tmp/ds.jpg')
