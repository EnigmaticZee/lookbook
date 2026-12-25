from talk import *
n='rich_tariq'
if not Path('refs/talk_rich_tariq.jpg').exists(): cv2.imwrite('refs/talk_rich_tariq.jpg',crop('setB/pictures/tariq__gpt26__t1',.10,.20,.80),[1,94])
d=5.998776
def h3():
    m,b=bodies(n,res='1080P')['h3turbo']; b['duration']=round(d,2); go(m,b,'setB/talk',f'{n}__h3turbo_1080__t1',inputs={'line':'t3'},note='benchmark B talk h3turbo 1080')
many([job(n,k,d,out='setB/talk') for k in('klingav','heygen','omni2')]+[h3])
