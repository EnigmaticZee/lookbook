from three_way import *
from PIL import Image
S={'walk__now__t1':'walk','walk__rich__t2':'walk','mug__now__t1':'mug','mug__rich__t2':'mug'}
T={'walk':'Change only the head of the man in the coat: he now looks straight ahead, directly away from us, so we see only the back of his head: short dark hair, neck hidden by the raised collar, symmetrical, no face, no nose, no beard, no profile at all. ',
 'mug':'Change only the head of the man in the cap: he now looks away from us toward the far back wall, so we see only the back of his knitted cap, a little short grey hair under it and his collar: no ear side, no face, no nose, no beard, no profile at all. '}
def f(n):
    b={'prompt':T[S[n]]+'Keep everything else in the picture exactly the same: his body, hands, clothes, the room or street, the light, the ink style and the framing.'+PX.TAIL,'image_urls':[url(f'three/pictures/{n}.png')],'num_images':1,'aspect_ratio':'9:16','resolution':'2K','output_format':'png'}
    return lambda: go('fal-ai/nano-banana-pro/edit',b,'three/pictures',n+'_fix',inputs={'from':n},note='three-way head turned away '+n)
many([f(n) for n in S],4)
im=Image.new('RGB',(4*420,746))
for i,n in enumerate(S): im.paste(Image.open(f'three/pictures/{n}_fix.png').convert('RGB').resize((420,746)),(i*420,0))
im.save('review/tmp/fix.jpg')
