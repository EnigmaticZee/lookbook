"""Creator-facing comparisons. Only results that hold today's quality, plus what we use today as the yardstick. Labels: USED TODAY = Episode 2 remake; (THE ANNEX) = what The Annex uses."""
import subprocess,sys,base64; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont
O=Path('FOR REVIEW'); O.mkdir(exist_ok=True); T=Path('review/tmp'); T.mkdir(exist_ok=True)
F=lambda s,b=1: ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',s,index=1 if b else 0)
CAD=1.42; c=lambda u,d=2:f'C${u*CAD:.{d}f}'
GREEN,GOLD,GREY=(46,160,100),(214,158,46),(70,74,82)
def label(w,h,name,price,tag,s):
    im=Image.new('RGB',(w,h),(16,18,22)); d=ImageDraw.Draw(im); col={'today':GOLD,'pick':GREEN}.get(tag[0],GREY); t=tag[1]
    d.rectangle((0,0,w,int(s*1.7)),fill=col); d.text((s*.4,s*.25),t,fill='black' if tag[0]=='today' else 'white',font=F(s))
    d.text((s*.4,s*2),name,fill='white',font=F(s)); d.text((s*.4,s*3.25),price,fill=(200,204,210),font=F(int(s*.9),0)); return im
NOW=('today','USED TODAY'); NOWX=('today','USED TODAY  (THE ANNEX TOO)'); PICK=('pick','MY PICK'); ALT=('alt','ALSO GOOD'); ANX=('alt','(THE ANNEX)')
def sheet(out,title,rows,cols,w=560,s=26):
    h=w*16//9; lh=int(s*4.8); H=90+sum(h+lh+16 for _ in rows); im=Image.new('RGB',(len(cols)*(w+16)+16,H),(28,30,35)); d=ImageDraw.Draw(im); d.text((16,24),title,fill='white',font=F(38))
    for r,row in enumerate(rows):
        for i,(p,(n,pr,t)) in enumerate(zip(row,cols)):
            x,y=16+i*(w+16),90+r*(h+lh+16); im.paste(label(w,lh,n,pr,t,s),(x,y)); im.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(x,y+lh))
    im.save(O/out,quality=88)
def video(out,parts,w=540,audio=False):
    """parts: list of rows [(clip,name,price,tag),...]; every row plays side by side, rows follow each other"""
    h=w*16//9; h-=h%2; lh=126; n=max(map(len,parts)); W=n*w; segs=[]
    for r,row in enumerate(parts):
        inp=[]; f=''
        for i,(p,nm,pr,t) in enumerate(row):
            l=T/f'{Path(out).stem}_{r}_{i}.png'; label(w,lh,nm,pr,t,24).save(l); inp+=['-i',str(p),'-loop','1','-framerate','24','-i',str(l)]
            f+=f'[{2*i}:v]scale={w}:{h}:flags=lanczos,setsar=1,fps=24[v{i}];[{2*i+1}:v]setsar=1,fps=24[l{i}];[l{i}][v{i}]vstack=shortest=1[c{i}];'
        k=len(row); f+=(''.join(f'[c{i}]' for i in range(k))+f'hstack=inputs={k}:shortest=1' if k>1 else '[c0]null')+f',pad={W}:{h+lh}:(ow-iw)/2:0:color=0x1c1e23,format=yuv420p[o]'
        s=T/f'{Path(out).stem}_{r}.mp4'; a=['-map','0:a','-c:a','aac','-ar','44100','-ac','2'] if audio else []
        subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',f,'-map','[o]',*a,'-c:v','libx264','-crf','21','-preset','fast','-shortest',str(s)],check=True); segs.append(s)
    lst=T/f'{Path(out).stem}.txt'; lst.write_text(''.join(f"file '{s.resolve()}'\n" for s in segs)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(lst),'-c','copy','-movflags','+faststart',str(O/out)],check=True)
P=lambda s,k,t=1,S='A':next(p for p in Path(f'set{S}/pictures').glob(f'{s}__{k}__t{t}.*') if p.suffix!='.json')
M=lambda s,k,t=1,S='A':f'set{S}/motion/{s}__{k}__t{t}.mp4'
K=lambda s,k,t=1,S='A':f'set{S}/talk/{s}__{k}__t{t}.mp4'
NBP=('Nano Banana Pro',c(.15)+' a picture',NOWX); GPT=('GPT Image 2.6 Flare',c(.0633)+' a picture',PICK)
def lp():
    enc=lambda p:f'data:audio/{"mp4" if str(p).endswith("m4a") else "mpeg"};base64,'+base64.b64encode(Path(p).read_bytes()).decode()
    L={'f5':"Fox: Allah doesn't say it just is…",'f6':'Fox: Let him look…','v1':'Fox, inner voice: Nothing, he says.','v4':'Fox, inner voice: When will you open yours?','t3':'Tariq: My son stopped praying…','t5':'Tariq: I was born Muslim…'}
    V=[('v3','ElevenLabs v3',c(.1)+' per 1,000 letters','USED TODAY'),('v4','ElevenLabs v4',c(.08)+' per 1,000 letters',''),('v4turbo','ElevenLabs v4 Turbo',c(.04)+' per 1,000 letters','')]
    S=[('v2','Sound Effects v2',c(.002,4)+' a second','USED TODAY'),('v3','Sound Effects v3',c(.002,4)+' a second',''),('sonilo','Sonilo',c(.0018,4)+' a second','')]
    N={'knock':'Knock on a wooden door','unwrap':'String and cloth opening','rain':'Rain on the kitchen window'}; h=''
    cell=lambda n,p,t,au:f'<div class="c {"now" if t else ""}"><b>{n}</b>{f"<i>{t}</i>" if t else ""}<small>{p}</small>{au}</div>'
    h+='<h2>Voices</h2><p>Same voice names (Chris for Fox, Bill for Tariq), same words. Two takes of each. One flawed take is left out.</p>'
    for l,t in L.items(): h+=f'<h3>{t}</h3><div class="r">'+''.join(cell(n,p,tg,''.join(f'<audio controls preload="none" src="{enc(f"setA/voice/{l}__{k}__t{i}.mp3")}"></audio>' for i in(1,2) if (l,k,i)!=('v1','v4turbo',2))) for k,n,p,tg in V)+'</div>'
    h+='<h2>Sound effects</h2><p>One take of each.</p>'
    for l,t in N.items(): h+=f'<h3>{t}</h3><div class="r">'+''.join(cell(n,p,tg,f'<audio controls preload="none" src="{enc(next(q for q in Path("setA/sfx").glob(f"{l}__{k}__t1.*") if q.suffix!=".json"))}"></audio>') for k,n,p,tg in S)+'</div>'
    (O/'5 Voices and sounds - listening page.html').write_text('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Voices and sounds</title><style>body{font:17px/1.5 -apple-system,sans-serif;background:#14161a;color:#e8eaee;max-width:1000px;margin:auto;padding:24px}h3{margin:28px 0 8px}.r{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.c{background:#20242b;border-radius:10px;padding:14px;border:2px solid #20242b}.now{border-color:#d69e2e}i{font-style:normal;background:#d69e2e;color:#000;border-radius:5px;padding:2px 7px;margin-left:8px;font-size:13px;font-weight:700}small{display:block;color:#aab}audio{width:100%;margin-top:8px}</style><h1>Voices and sounds</h1>'+h)
def pics():
    sheet('1 Pictures - current look.jpg','Pictures, current look',[(P(s,'nbpro',NB.get(s,1)),P(s,'gpt26',GP.get(s,1))) for s in('reach','pass','tariq','foxstand','unwrap','street')],[NBP,GPT])
    sheet('2 Pictures - richer look.jpg','Pictures, richer look for a later season',[(P(s,'nbpro',1,'B'),P(s,'gpt26',1,'B')) for s in('pass','tariq')],[NBP,GPT])
SD=('Seedance 1.5 Pro, 720p',c(.1296)+' for 5 s',('today','USED TODAY  +  MY PICK')); H3=('H3 Max Turbo, 768p',c(.2)+' for 5 s',ALT); KA=('Kling v3 Standard',c(.42)+' for 5 s',ANX)
def trim(p,t):
    o=T/('trim_'+Path(p).name); subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-t',str(t),'-an','-c:v','libx264','-crf','14',str(o)],check=True); return str(o)
def motion(): video('3 Motion.mp4',[[(M('pass','sd15',2),*SD),(M('pass','h3turbo',2),*H3),(M('pass','kling3'),*KA)],[(M('street','sd15'),*SD),(M('street','h3turbo'),*H3)],[(trim(M('reach','sd15'),2.6),*SD),(trim(M('reach','h3turbo'),2.6),*H3)],[(M('tariq','sd15'),*SD)]])
def motionB(): video('3b Motion - richer look.mp4',[[(M('rich_pass','sd15',1,'B'),*SD),(M('rich_pass','sd15_1080',1,'B'),'Seedance 1.5 Pro, 1080p',c(.2592)+' for 5 s',ALT),(M('rich_pass','kling3',1,'B'),*KA)]])
KV=('Kling Avatar v2 Standard',c(.0562,3)+' a second',NOW); HG=('HeyGen Avatar 6 Turbo',c(.05,3)+' a second',PICK)
def talk():
    video('4 Talking.mp4',[[(K('fox','klingav'),*KV),(K('fox','heygen'),*HG)],[(K('tariq','klingav',2),*KV),(K('tariq','heygen',2),*HG)],[(K('foxlong','heygen'),*HG)]],w=620,audio=True)
    video('4b Talking - richer look.mp4',[[(K('rich_tariq','klingav',1,'B'),*KV),(K('rich_tariq','heygen',1,'B'),*HG)]],w=620,audio=True)
NB={'reach':2,'pass':1,'tariq':1,'foxstand':1,'unwrap':1,'street':1}; GP={'reach':1}
if __name__=='__main__': [globals()[a]() for a in sys.argv[1:]]
