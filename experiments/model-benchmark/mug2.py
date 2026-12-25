from annex_move import *
BASE_='The man seen from behind sits with his head bowed and completely still, looking down and away from us: only the back of his cap and his hair show, his head never turns, lifts or moves. The mug stays on the table; his hand slowly turns it a little by the handle, then his fingers tighten around it. His shoulders rise and fall with one heavy breath. '
AN='Keep the painted ink graphic novel style exactly. '+BASE_+'Steam drifts from the kettle. Static camera, very slow push in.'
NO=MO.K+'Locked camera. '+BASE_.replace('The mug stays on the table','The mug stays where it is')+'Steam drifts softly from the mug. The lamp stays steady.'
MV['mug']=AN; _c=clip
def ren(j,name): return j
i=url(start('mug')); n=url('three/pictures/mug__now__t1_fix.png') 
cv2.imwrite('refs/start_mug_now.jpg',cv2.resize(cv2.imread('three/pictures/mug__now__t1_fix.png'),(1080,1920),interpolation=cv2.INTER_AREA),[1,95]); n=url('refs/start_mug_now.jpg')
SD='fal-ai/bytedance/seedance/v1.5/pro/image-to-video'
J=[(('fal-ai/kling-video/v3/standard/image-to-video'),{'prompt':AN,'start_image_url':i,'duration':'5','generate_audio':False,'negative_prompt':NEG+', turning head, face, profile','cfg_scale':.5},'annex_mug__kling3__t2'),
   (SD,{'prompt':AN,'image_url':i,'aspect_ratio':'9:16','resolution':'1080p','duration':'5','camera_fixed':False,'generate_audio':False},'annex_mug__sd15_1080__t2'),
   (SD,{'prompt':NO,'image_url':n,'aspect_ratio':'9:16','resolution':'720p','duration':'5','camera_fixed':True,'generate_audio':False},'mug_now__sd15__t2')]
many([lambda m=m,b=b,o=o: go(m,b,'three/motion',o,note='three-way mug remake, head still: '+o) for m,b,o in J],3)
R=[]
for (m,b,o),q in zip(J,((.25,.44,.6,.62),(.25,.44,.6,.62),(0,.37,.42,.6))):
    v=cv2.VideoCapture(f'three/motion/{o}.mp4');N=int(v.get(7));W,H=int(v.get(3)),int(v.get(4));w=[int(N*x) for x in(.05,.25,.45,.6,.75,.95)];r=[];g=[]
    for k in range(N):
        ok,f=v.read()
        if ok and k in w: r.append(cv2.resize(f[int(q[1]*H):int(q[3]*H),int(q[0]*W):int(q[2]*W)],(260,250))); g.append(cv2.resize(f,(260,462)))
    R+=[np.hstack(r),np.hstack(g)]
cv2.imwrite('review/tmp/mug2.jpg',np.vstack(R))
