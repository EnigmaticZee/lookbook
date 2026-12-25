"""Cost per finished episode from Episode 3's shot plans, at the prices really billed. US$ in, C$ out at 1.42."""
CAD=1.42; NBP,GPT=.15,.0633
sd=lambda s:max(4,s)*.0259; sdhd=lambda s:max(4,s)*.0518; kl=lambda s:max(3,s)*.084
REDO={'pic':1.25,'talk':1.5,'move':1.25}   # Episode 2 remake: 2 of 12 pictures repainted; many talking clips made twice. Same allowance for every option.
SND=lambda new:.31+.04+(.02 if new else .15)
# talking = clips with a visible mouth (my reading of the sketch): (seconds of speech clip); the rest are motion clips, with their screen length
P25=dict(pics=25,talk=[2.8,2.3,3.5,2.4,2.5,4.4,4.1],move=[2.6,5.2,6.1,5.2,2.4,2.0,4.9,3.0,2.6,2.4,3.6,2.2,5.4,3.6,4.9,2.4,1.8,4.4])
P17=dict(pics=17,talk=[5.5,3.9,3.75,2.6,7.0,4.4],move=[2.4,6.5,4.8,6.3,4.3,7.3,1.9,5.1,3.1,8.5,4.1])
import math
def ep(p,pic,talk,move,new): 
    a=p['pics']*pic*REDO['pic']; b=sum(talk(s) for s in p['talk'])*REDO['talk']; c=sum(move(s) for s in p['move'])*REDO['move']; d=SND(new); return a,b,c,d,a+b+c+d
kav=lambda s:s*.0562*1.1; hg=lambda s:math.ceil(s)*.05; om=lambda s:s*.16
R=[('A now (Episode 2 way)',NBP,kav,sd,0),('A my pick',GPT,hg,sd,1),('B The Annex way',NBP,om,kl,0),('B my pick 720p',GPT,hg,sd,1),('B my pick 1080p',GPT,hg,sdhd,1)]
for n,p in(('25 shots',P25),('17 shots',P17)):
    assert len(p['talk'])+len(p['move'])==p['pics'],n
    for r in R:
        x=ep(p,*r[1:]); print(n,f'{r[0]:24s}','US$ '+' '.join(f'{v:5.2f}' for v in x),'| C$',f'{x[-1]*CAD:5.2f}','| episodes in US$250:',int(250/x[-1]),'| 8 a month C$',round(8*x[-1]*CAD))
# Episode 2 remake repriced
print('Ep2 remake pictures C$',round(1.8*CAD,2),'->',round(12*GPT*CAD,2),' whole 7.40 ->',round(7.40-1.8+12*GPT,2))
