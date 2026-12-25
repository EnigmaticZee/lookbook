"""Today's look vs a cheaper Annex vs The Annex: the same moments, each made the whole way through. Pictures: Nano Banana Pro for all three."""
import sys; from talk import *; import pictures as PX
SH={
 'walk':(['street','foxback'],f'The first reference is the man and the street style, the second is the man. Picture: a narrow city street of old brick houses and small closed shops at night after rain. Low camera behind {PX.FOX}. He walks away from us in the middle of the wet pavement, seen fully from behind from head to shoes, the back of his head only. Warm light from one side window and a street lamp falls on the wet ground. The air is dry and clear, no falling rain, no white lines. Exactly one man.',
   'Real worn detail everywhere: chipped brick, iron railings, drainpipes, a parked bicycle, steps, plants in pots, a striped shop awning, loose leaves on the wet stone, steam from a grate. Muted colors: brick red, olive, walnut brown, ochre, deep teal. The coat shows weave, folds and seams.'),
 'mug':(['tariq','kitchen'],f'The first reference is the man, the second is the kitchen. Picture: side view across a small kitchen at night. {PX.TAR} sits at the wooden table on the left, seen from behind and slightly to the side, so only the back of his cap, his shoulder and his arm show, never his face. His right hand holds a mug resting on the table. Across the table is an empty wooden chair. A warm hanging lamp above the table, a dark window behind. Exactly one man, exactly two hands with five fingers each.',PX.EXTRA['tariq'].replace('the face','his head')),
 'speak':(['tariq'],f'The reference is the man and the kitchen. Picture: medium close view at table height. {PX.TAR} sits facing us behind the wooden table, framed from the waist up, one hand around a mug, the other resting on the table. A warm hanging lamp above. Only his beard and closed lips are softly edged by dim amber light. Exactly one man, exactly two hands with five fingers each.',PX.EXTRA['tariq'])}
def pic(s,rich,t=1):
    r,p,x=SH[s]; m='fal-ai/nano-banana-pro/edit'
    b={'prompt':(PX.RICH if rich else PX.STYLE)+p+(' '+x if rich else '')+PX.FACE+PX.TAIL,'image_urls':[url(f'refs/{q}.jpg') for q in r],'num_images':1,'aspect_ratio':'9:16','resolution':'2K','output_format':'png'}
    return lambda: go(m,b,'three/pictures',f'{s}__{"rich" if rich else "now"}__t{t}',inputs={'refs':r},note=f'three-way picture {s} {"rich" if rich else "now"} take {t}')
if __name__=='__main__':
    Path('three/pictures').mkdir(parents=True,exist_ok=True)
    many([pic(s,r,t) for s in SH for r in(0,1) for t in(1,2)],12)
    from PIL import Image
    F=sorted(Path('three/pictures').glob('*.png')); im=Image.new('RGB',(4*330,3*587))
    for i,f in enumerate(F): im.paste(Image.open(f).convert('RGB').resize((330,587)),(i%4*330,i//4*587))
    im.save('review/tmp/three_p.jpg'); print([f.stem for f in F])
