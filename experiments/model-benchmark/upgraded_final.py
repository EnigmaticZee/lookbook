from make_review import *
E=Path('three/edit'); FT='/System/Library/Fonts/Avenir Next.ttc'
run=lambda *a: subprocess.run(['ffmpeg','-v','error','-y',*map(str,a)],check=True)
S=[('walk',5.0),('mug',5.0),('speak',5.4)]
# today's shots: our finish = no grade, caption, clean-up of Kling's captions
cap=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(cap); f=ImageFont.truetype(FT,56,index=2)
for i,l in enumerate(['My son stopped praying.','He listens to you. Talk to him.']):
    d.text((540,1400+i*76),l,font=f,fill=(233,228,214,255),anchor='mm',stroke_width=4,stroke_fill=(11,13,16,255))
cap.save(T/'cap.png')
SRC={'walk':'three/motion/up_walk__sd15__t1.mp4','mug':'three/motion/up_mug__sd15__t1.mp4','speak':'three/talk/v4speak_rich__heygen__t1.mp4'}
(E/'up').mkdir(exist_ok=True)
for n,L in S:
    v='scale=1080:1920:flags=lanczos,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration=2'
    if n=='speak': run('-i',SRC[n],'-i',T/'cap.png','-filter_complex',f"[0:v]{v}[a];[a][1:v]overlay=enable='gt(t,0.35)'[o]",'-map','[o]','-t',L,'-an','-crf','14',E/f'up/{n}.mp4')
    else: run('-i',SRC[n],'-vf',v,'-t',L,'-an','-crf','14',E/f'up/{n}.mp4')
V={'annex':('THE ANNEX',GREY,'Kling v3 + Kling Avatar','C$17.15 an episode'),'cheaper':('CHEAPER ANNEX',GREEN,'Seedance 1080p + HeyGen','C$13.55 an episode'),'today':('OUR CURRENT VERSION',GOLD,'Seedance 720p + Kling Avatar','C$11.50 an episode')}
V['up']=('UPGRADED CURRENT LOOK',GREEN,'Seedance 720p + HeyGen','C$10.85 an episode'); V['cheaper']=('CHEAPER ANNEX',GREY)+V['cheaper'][2:]; O_=['today','up','cheaper']
seg=lambda v,n: E/f'{v}/{n}.mp4' if v in('today','up') else sorted((E/v/'cache').glob(f'{n}_*.mp4'),key=lambda p:p.stat().st_mtime)[-1]
def tag(v,w,h,s):
    a,c_,m,p=V[v]; im=Image.new('RGB',(w,h),(16,18,22)); d=ImageDraw.Draw(im); d.rectangle((0,0,w,int(s*1.7)),fill=c_); d.text((s*.5,s*.25),a,fill='black' if v=='today' else 'white',font=F(s)); d.text((s*.5,s*2),m,fill='white',font=F(int(s*.9),0)); d.text((s*.5,s*3.15),p,fill=(200,204,210),font=F(int(s*.9),0)); return im
A=T/'three.wav'; run('-f','lavfi','-t','10','-i','anullsrc=r=44100:cl=mono','-i','refs/talk_v4speak_now.wav','-filter_complex','[1:a]volume=7dB,apad[b];[0:a][b]concat=n=2:v=0:a=1','-t','15.4',A)
W_,H_=640,1138; LH=128; parts=[]
for n,L in S:
    inp=[];fl=''
    for i,v in enumerate(O_):
        tag(v,W_,LH,27).save(T/f'tag_{v}.png'); inp+=['-i',seg(v,n),'-loop','1','-framerate','30','-i',T/f'tag_{v}.png']; fl+=f'[{2*i}:v]scale={W_}:{H_}:flags=lanczos,setsar=1[v{i}];[{2*i+1}:v]setsar=1[l{i}];[l{i}][v{i}]vstack=shortest=1[c{i}];'
    run(*inp,'-filter_complex',fl+'[c0][c1][c2]hstack=3,format=yuv420p[o]','-map','[o]','-t',L,'-r','30','-crf','18',T/f'upg_{n}.mp4'); parts.append(T/f'upg_{n}.mp4')
def join(ps,out):
    l=T/'three.txt'; l.write_text(''.join(f"file '{Path(p).resolve()}'\n" for p in ps)); run('-f','concat','-safe','0','-i',l,'-i',A,'-map','0:v','-map','1:a','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',out)
join(parts,O/'7 UPGRADED LOOK - side by side.mp4')
join([seg('up',n) for n,_ in S],O/'7a Upgraded current look - full screen.mp4')
# finished frames, large
w,h=700,1244; im=Image.new('RGB',(3*(w+16)+16,3*(h+16)+170),(28,30,35))
for i,v in enumerate(O_):
    im.paste(tag(v,w,140,30),(16+i*(w+16),12))
    for j,(n,L) in enumerate(S):
        run('-ss',1.6,'-i',seg(v,n),'-frames:v','1',T/'f.png'); im.paste(Image.open(T/'f.png').convert('RGB').resize((w,h),Image.LANCZOS),(16+i*(w+16),164+j*(h+16)))
im.save(O/'7 UPGRADED LOOK - finished frames.jpg',quality=90)
