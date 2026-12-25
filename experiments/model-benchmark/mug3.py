from mug2 import NO,SD,url,go,cv2,np
n=url('refs/start_mug_now.jpg')
go(SD,{'prompt':NO,'image_url':n,'end_image_url':n,'aspect_ratio':'9:16','resolution':'720p','duration':'5','camera_fixed':True,'generate_audio':False},'three/motion','mug_now__sd15__t3',note='three-way mug today, same first and last frame')
v=cv2.VideoCapture('three/motion/mug_now__sd15__t3.mp4');N=int(v.get(7));W,H=int(v.get(3)),int(v.get(4));w=[int(N*x) for x in(.05,.2,.35,.5,.65,.8,.95)];r=[];g=[]
for k in range(N):
    ok,f=v.read()
    if ok and k in w: r.append(cv2.resize(f[int(.37*H):int(.6*H),:int(.42*W)],(260,250))); g.append(cv2.resize(f,(260,462)))
cv2.imwrite('review/tmp/mug3.jpg',np.vstack([np.hstack(r),np.hstack(g)]))
