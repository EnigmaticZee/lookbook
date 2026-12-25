from bench import *
P['elevenlabs/sound-effects/v3']=lambda b:.002*float(b['duration_seconds']); P['sonilo/v1.1/text-to-sound-effects']=lambda b:.0018*float(b['duration'])
S={'knock':('Three calm knocks of a knuckle on an old wooden bedroom door, close, quiet hallway at night, no voices, no music',3),
 'unwrap':('Thin string pulled loose, then soft cotton cloth folded open around a hardback book on a wooden table, close and quiet, no voices, no music',4),
 'rain':('Steady rain on a kitchen window at night, heard from inside a quiet room, no thunder, no voices, no music',8)}
J=[]
for k,(t,d) in S.items():
    J+=[lambda k=k,t=t,d=d:go('fal-ai/elevenlabs/sound-effects/v2',{'text':t,'duration_seconds':d},'setA/sfx',f'{k}__v2__t1'),
        lambda k=k,t=t,d=d:go('elevenlabs/sound-effects/v3',{'text':t,'duration_seconds':d},'setA/sfx',f'{k}__v3__t1'),
        lambda k=k,t=t,d=d:go('sonilo/v1.1/text-to-sound-effects',{'prompt':t,'duration':d},'setA/sfx',f'{k}__sonilo__t1')]
if __name__=='__main__': many(J,3)
