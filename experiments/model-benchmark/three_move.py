from motion import *; import talk as TK
N={'walk_now':'walk__now__t1_fix','walk_rich':'walk__rich__t2_fix','mug_now':'mug__now__t1_fix','mug_rich':'mug__rich__t2_fix'}
W=K+'The camera follows slowly and smoothly behind the man at the same distance as he walks away from us with natural steps, coat hem moving a little. He never turns his head: only the back of his head shows. Reflections shimmer on the wet ground. The air stays dry, no rain.'
U=K+'Locked camera. The man seen from behind slowly lifts the mug toward his mouth, pauses, and lowers it again to the table. He never turns his head: only the back of his cap shows. Steam drifts softly. The lamp stays steady.'
for k,v in N.items(): START[k]=f'three/pictures/{v}.png'; PR[k]=(W if 'walk' in k else U)+(' Steam rises softly from the grate.' if k=='walk_rich' else '')
def mv(k,s):
    def f():
        m,b=body(k.replace('_1080',''),s,5)
        if '1080' in k: b['resolution']='1080p'
        go(m,b,'three/motion',f'{s}__{k}__t1',inputs={'start':START[s]},note=f'three-way motion {s} {k}')
    return f
D={}
for r in('now','rich'):
    im=cv2.resize(cv2.imread(f'three/pictures/speak__{r}__t1.png'),(1080,1920),interpolation=cv2.INTER_AREA); TK.EX[f'v4speak_{r}']='His free hand lifts slightly off the table in a small tired gesture, then rests again. The other hand stays on the mug.'
    TK.SRC[f'v4speak_{r}']=(0,0,'setA/voice/t3__v4__t1.mp3'); D[r]=TK.prep(f'v4speak_{r}',im,'setA/voice/t3__v4__t1.mp3')
tk=lambda r,k:TK.job(f'v4speak_{r}',k,D[r],out='three/talk')
if __name__=='__main__':
    many([mv(k,s) for s,ks in {'walk_now':['sd15'],'mug_now':['sd15'],'walk_rich':['sd15_1080','kling3'],'mug_rich':['sd15_1080','kling3']}.items() for k in ks]+[tk('now','klingav'),tk('rich','klingav'),tk('rich','heygen')],9)
