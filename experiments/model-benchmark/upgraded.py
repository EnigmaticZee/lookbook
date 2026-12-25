"""Upgraded current look: our own style words plus rich detail, Seedance 720p, HeyGen."""
from three_way import *; import motion as MO
SD='fal-ai/bytedance/seedance/v1.5/pro/image-to-video'
def st(n,o):
    if not Path(o).exists(): cv2.imwrite(o,cv2.resize(cv2.imread(f'three/pictures/{n}.png'),(1080,1920),interpolation=cv2.INTER_AREA),[1,95])
    return url(o)
w=st('walk__rich__t2_fix','refs/start_up_walk.jpg'); m=st('mug__rich__t2_fix','refs/start_up_mug.jpg')
W=MO.K+'The camera follows slowly and smoothly behind the man at the same distance as he walks away from us with natural steps, coat hem moving a little. He never turns his head: only the back of his head shows. Reflections shimmer on the wet ground. Steam rises softly from the grate. The air stays dry, no rain.'
U=MO.K+'Locked camera. The man seen from behind sits with his head completely still, looking away from us: only the back of his cap and his hair show, his head never turns or moves. The mug stays where it is; his fingers slowly tighten around it. His shoulders rise and fall with one heavy breath. Steam drifts softly from the pot and the mug. The lamp stays steady.'
B={'aspect_ratio':'9:16','resolution':'720p','duration':'5','generate_audio':False}
many([lambda: go(SD,{'prompt':W,'image_url':w,'camera_fixed':False}|B,'three/motion','up_walk__sd15__t1',note='upgraded current look walk'),
      lambda: go(SD,{'prompt':U,'image_url':m,'end_image_url':m,'camera_fixed':True}|B,'three/motion','up_mug__sd15__t1',note='upgraded current look mug')],2)
R=[]
for f,q in(('three/motion/up_walk__sd15__t1',(.3,.27,.7,.45)),('three/motion/up_mug__sd15__t1',(0,.37,.42,.6)),('three/talk/v4speak_rich__heygen__t1',(.33,.27,.7,.5))):
    v=cv2.VideoCapture(f+'.mp4');N=int(v.get(7));Wd,H=int(v.get(3)),int(v.get(4));k_=[int(N*x) for x in(.05,.25,.45,.6,.75,.95)];r=[];g=[]
    for k in range(N):
        ok,a=v.read()
        if ok and k in k_: r.append(cv2.resize(a[int(q[1]*H):int(q[3]*H),int(q[0]*Wd):int(q[2]*Wd)],(260,230))); g.append(cv2.resize(a,(260,462)))
    R+=[np.hstack(r),np.hstack(g)]
cv2.imwrite('review/tmp/up.jpg',np.vstack(R))
