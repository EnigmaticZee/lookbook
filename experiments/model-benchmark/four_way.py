"""Today / my pick / cheapest / The Annex, side by side. Rejected results of candidate models are left as a grey panel; today's and The Annex's models are always shown, as the yardstick."""
from make_review import *
import make_review as R
MU=('Muse Image 2',c(.01,3)+' a picture',('alt','CHEAPEST THAT CAN MATCH TODAY'))
def grid(out,title,sub,cols,rows,w=430,s=17):
    h=w*16//9; lh=int(s*4.8); top=130; im=Image.new('RGB',(len(cols)*(w+14)+14,top+len(rows)*(h+lh+58)),(28,30,35)); d=ImageDraw.Draw(im)
    d.text((14,18),title,fill='white',font=F(36)); d.text((14,72),sub,fill=(200,204,210),font=F(22,0)); y=top
    for nm,row in rows:
        d.text((14,y+4),nm,fill='white',font=F(26)); y+=42
        for i,(p,cl) in enumerate(zip(row,cols)):
            x=14+i*(w+14); im.paste(label(w,lh,*cl,s),(x,y))
            if p and p!='untested': im.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(x,y+lh))
            else:
                d.rectangle((x,y+lh,x+w,y+lh+h),fill=(44,47,54)); d.text((x+w/2,y+lh+h/2),('Not tested\non this shot' if p else 'Failed this shot,\nso it is left out'),fill=(190,194,200),font=F(26,0),anchor='mm',align='center')
        y+=h+lh+16
    im.save(O/out,quality=88); print(out,im.size)
def pics():
    t=lambda n,k:(n[0]+f', example {k}',n[1],n[2]); cols=[t(NBP,1),t(NBP,2),t(GPT,1),t(GPT,2),MU]
    A={'reach':('Fox reaches for the bundle',(1,2),(1,2),2),'pass':('Handing over the book',(1,2),(1,3),1),'tariq':('Tariq at the table',(1,2),(1,2),1),'foxstand':('Fox in the kitchen',(1,2),(2,3),None),'unwrap':('Opening the cloth',(1,2),(2,3),None),'street':('Walking in the rain',(1,2),(2,3),1)}
    rows=[(n,[P(s,'nbpro',a[0]),P(s,'nbpro',a[1]),P(s,'gpt26',g[0]),P(s,'gpt26',g[1]),P(s,'muse2',m) if m else None]) for s,(n,a,g,m) in A.items()]
    sub='The Annex uses the same picture model as we do today, so the gold columns are both.'
    grid('1a Pictures - current look, part 1.jpg','Pictures, current look (1 of 2)',sub,cols,rows[:3]); grid('1b Pictures - current look, part 2.jpg','Pictures, current look (2 of 2)',sub,cols,rows[3:])
    B=lambda s,k:P(s,k,1,'B')
    grid('2 Pictures - richer look.jpg','Pictures, richer look for a later season',sub,[NBP,GPT,MU],[('Handing over the book',[B('pass','nbpro'),B('pass','gpt26'),None]),('Tariq at the table',[B('tariq','nbpro'),B('tariq','gpt26'),'untested']),('Fox reaches for the bundle',[B('reach','nbpro'),None,B('reach','muse2')])],w=560,s=22)
SDA=('Seedance 1.5 Pro, 720p',c(.1296)+' for 5 s',('today','TODAY + MY PICK + CHEAPEST')); KX=('Kling v3 Standard',c(.42)+' for 5 s',('alt','THE ANNEX'))
def motion():
    video('3a Motion - current look.mp4',[[(M('pass','sd15',2),*SDA),(M('pass','kling3'),*KX)],[(M('street','sd15'),*SDA),(M('street','kling3'),*KX)],[(trim(M('reach','sd15'),2.6),*SDA),(trim(M('reach','kling3'),2.6),*KX)],[(M('unwrap','sd15'),*SDA),(M('unwrap','kling3'),*KX)],[(M('tariq','sd15'),*SDA)]],w=620)
    C7=('Seedance 1.5 Pro, 720p',c(.1296)+' for 5 s',('today','TODAY + CHEAPEST')); C1=('Seedance 1.5 Pro, 1080p',c(.2592)+' for 5 s',PICK)
    B=lambda s,k:M(s,k,1,'B')
    video('3b Motion - richer look.mp4',[[(B('rich_pass','sd15'),*C7),(B('rich_pass','sd15_1080'),*C1),(B('rich_pass','kling3'),*KX)],[(trim(B('rich_reach','sd15'),2.6),*C7),(trim(B('rich_reach','sd15_1080'),2.6),*C1),(trim(B('rich_reach','kling3'),2.6),*KX)]],w=620)
if __name__=='__main__': [globals()[a]() for a in (sys.argv[1:] or ['pics','motion'])]
