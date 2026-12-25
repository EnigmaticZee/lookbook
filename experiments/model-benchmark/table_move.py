import json, subprocess, cv2, numpy as np
from bench import go, url
s='refs/start_up_mug_table.jpg'; cv2.imwrite(s,cv2.resize(cv2.imread('three/pictures/mug__rich__table1.png'),(1080,1920),interpolation=cv2.INTER_AREA),[1,95]); u=url(s)
r=json.load(open('three/motion/up_mug__sd15__t1.json'))['request']; r['image_url']=r['end_image_url']=u
r['prompt']+=' Outside the window heavy rain keeps falling fast and drops run down the glass. No rain inside the room.'
go('fal-ai/bytedance/seedance/v1.5/pro/image-to-video',r,'three/motion','up_mug_table__sd15__t1',note='upgraded kitchen with rain and big table')
v=cv2.VideoCapture('three/motion/up_mug_table__sd15__t1.mp4'); F=[]
while True:
    ok,a=v.read()
    if not ok: break
    F.append(a)
H,W=F[0].shape[:2]; g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(float) for f in F]; w=lambda y0,y1,x0,x1:np.mean([np.abs(g[i+1][int(y0*H):int(y1*H),int(x0*W):int(x1*W)]-g[i][int(y0*H):int(y1*H),int(x0*W):int(x1*W)]).mean() for i in range(len(g)-1)])
print('frames',len(F),'window movement',round(w(.22,.31,.16,.33),2),'old wall',round(w(.02,.08,.5,.9),2))
k=[int(len(F)*x) for x in (.05,.25,.45,.65,.85,.97)]
cv2.imwrite('/tmp/m.jpg',np.vstack([np.hstack([cv2.resize(F[i],(300,533)) for i in k]),np.hstack([cv2.resize(F[i][int(.18*H):int(.56*H),:int(.42*W)],(300,483)) for i in k])]))
