from annex_way import *; import motion as MO
# mug head turned away (paid edit); nose edge on the speaking still painted black here, free
b={'prompt':'Painted-noir graphic-novel style exactly as in the image. Edit this image: change only the head of the man in the cap: he now looks straight away from us toward the far cabinets, so we see only the back of his knitted cap, grey hair under it and his collar: no ear, no cheek, no face, no profile. Keep everything else exactly the same. No text, letters or numbers. No borders, no signature.','image_urls':[url('three/pictures/mug__annex__t1.png')],'num_images':1,'aspect_ratio':'9:16','resolution':'2K','output_format':'png'}
go('fal-ai/nano-banana-pro/edit',b,'three/pictures','mug__annex__t1_fix',inputs={'from':'mug__annex__t1'},note='three-way Annex head turned away')
a=cv2.imread('three/pictures/speak__annex__t2.png'); H,W=a.shape[:2]; k=.4*W/476; ox,oy=.33*W,.28*H
m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.int32([(ox+x*k,oy+y*k) for x,y in((196,340),(262,340),(262,398),(236,408),(222,404),(196,398))])],1.); m=cv2.GaussianBlur(m,(0,0),5)[...,None]
cv2.imwrite('three/pictures/speak__annex__t2_fix.png',(a*(1-m)+np.float32([1,1,1])*m).astype(np.uint8))

K='Keep the painted ink graphic novel style exactly. '
MV={'walk':K+'The man in the long coat, seen from behind, walks slowly away down the wet street with natural steps, coat hem moving, reflections shimmering on the stone. He never turns around. Static camera, very slow push in. Clear air.',
    'mug':K+'The man seen from behind sits at the table, slowly lifts the mug, stops halfway, and sets it back down. Steam drifts from the kettle; the lamp light shifts very slightly. He never turns around. Static camera, very slow push in.'}
NEG='morphing, warped face, extra fingers, extra hands, extra people, text, letters, captions, rain streaks indoors, smile'
ST={'walk':'walk__annex__t1','mug':'mug__annex__t1_fix','speak':'speak__annex__t2_fix'}
def start(s):
    o=f'refs/start_annex_{s}.jpg'
    if not Path(o).exists(): cv2.imwrite(o,cv2.resize(cv2.imread(f'three/pictures/{ST[s]}.png'),(1080,1920),interpolation=cv2.INTER_AREA),[1,95])
    return o
def clip(s,k):
    i=url(start(s)); R={'kling3':('fal-ai/kling-video/v3/standard/image-to-video',{'prompt':MV[s],'start_image_url':i,'duration':'5','generate_audio':False,'negative_prompt':NEG,'cfg_scale':.5}),
     'sd15_1080':('fal-ai/bytedance/seedance/v1.5/pro/image-to-video',{'prompt':MV[s],'image_url':i,'aspect_ratio':'9:16','resolution':'1080p','duration':'5','camera_fixed':False,'generate_audio':False})}[k]
    return lambda: go(*R,'three/motion',f'annex_{s}__{k}__t1',inputs={'start':ST[s]},note=f'three-way Annex motion {s} {k}')
TP='a tired older man quietly asks someone across the table for help, worried, his free hand lifting slightly off the table, natural small head movement, hands stay low, grave, no smile, no camera movement, clear dry air, no captions. The upper half of his face stays solid black shadow: no eyes, no nose'
def talk(k):
    i,w=url(start('speak')),'refs/talk_v4speak_now.wav'; d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',w])); u=url(w)
    R={'klingav':('fal-ai/kling-video/ai-avatar/v2/standard',{'image_url':i,'audio_url':u,'prompt':TP}),'heygen':('heygen/avatar-6/turbo/image-to-video',{'image_url':i,'audio_url':u,'motion_prompt':TP,'motion_expressiveness':'less','resolution':'1080p'})}[k]
    return lambda: go(*R,'three/talk',f'annex_speak__{k}__t1',seconds=d,inputs={'line':'t3 v4'},note=f'three-way Annex talk {k}')
if __name__=='__main__': many([clip(s,k) for s in MV for k in('kling3','sd15_1080')]+[talk('klingav'),talk('heygen')],6)
