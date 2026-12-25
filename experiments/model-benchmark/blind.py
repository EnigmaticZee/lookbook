"""Blind packs: names removed, letters shuffled per shot. The key stays in blind/KEY.json, which reviewers are never given."""
import random,json,cv2,subprocess; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont
random.seed(251226); B=Path('blind'); B.mkdir(exist_ok=True); KEY={}; ft=ImageFont.load_default(26)
def pics(tag,files,cols=4,w=450):
    files=files[:]; random.shuffle(files); h=w*16//9
    for pg in range(0,len(files),cols):
        im=Image.new('RGB',(cols*w,h+34)); d=ImageDraw.Draw(im)
        for i,f in enumerate(files[pg:pg+cols]):
            L=chr(65+pg+i); KEY[f'{tag}/{L}']=str(f); a=Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS); im.paste(a,(i*w,34)); d.text((i*w+8,2),L,fill='white',font=ft)
        im.save(B/f'{tag}_{pg//cols+1}.jpg',quality=90)
def clips(tag,files,n=8,w=230,rows=3,box=None):
    files=files[:]; random.shuffle(files); h=w*16//9 if not box else int(w*(box[3]-box[1])/(box[2]-box[0])*16/9)
    for pg in range(0,len(files),rows):
        fs=files[pg:pg+rows]; im=Image.new('RGB',(n*w,len(fs)*(h+34))); d=ImageDraw.Draw(im)
        for r,f in enumerate(fs):
            L=chr(65+pg+r); KEY[f'{tag}/{L}']=str(f); d.text((8,r*(h+34)+2),L,fill='white',font=ft); v=cv2.VideoCapture(str(f)); N=int(v.get(7)); want={round(i*(N-1)/(n-1)):i for i in range(n)}
            for j in range(N):
                ok,a=v.read()
                if ok and j in want:
                    if box: H,W=a.shape[:2]; a=a[int(box[1]*H):int(box[3]*H),int(box[0]*W):int(box[2]*W)]
                    im.paste(Image.fromarray(cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)[:,:,::-1]),(want[j]*w,r*(h+34)+34))
        im.save(B/f'{tag}_{pg//rows+1}.jpg',quality=88)
P=lambda d,s:sorted(q for q in Path(d).glob(f'{s}__*') if q.suffix in('.png','.jpg','.webp'))
V=lambda d,s:sorted(Path(d).glob(f'{s}__*.mp4'))
if __name__=='__main__':
    for s in('reach','pass','tariq','foxstand','unwrap','street'): pics('A-'+s,P('setA/pictures',s))
    for s in('reach','pass','tariq'): pics('B-'+s,P('setB/pictures',s))
    for s in('reach','unwrap','pass','street','tariq'): clips('AM-'+s,V('setA/motion',s))
    for s in('rich_reach','rich_pass'): clips('BM-'+s[5:],V('setB/motion',s))
    for s in('fox','tariq'): clips('AT-'+s,V('setA/talk',s)); clips('AT-mouth-'+s,V('setA/talk',s),n=12,w=150,rows=5,box=(.28,.08,.72,.36) if s=='fox' else (.25,.18,.70,.45))
    clips('BT-tariq',V('setB/talk','rich_tariq'))
    Path('blind_KEY.json').write_text(json.dumps(KEY,indent=1)); print(len(KEY),len(list(B.glob('*.jpg'))))
