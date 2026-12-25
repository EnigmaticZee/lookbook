import sys; from bench import *
STYLE='modern noir graphic novel illustration, detailed ink linework with fine cross-hatching and textured brushwork, painterly digital colour, dramatic chiaroscuro, deep teal-blue shadows, warm sodium-amber lamplight, heavy black ink shadows, cinematic composition, rich detail, present day. '
RICH='modern noir graphic novel illustration, detailed ink linework with fine cross-hatching and textured brushwork, painterly digital colour, dramatic chiaroscuro, deep teal-blue shadows, warm amber lamplight, cinematic composition, extremely rich painted detail and depth, present day. '
TAIL=' No readable text, no letters, no signs, no logos, no Arabic writing, no calligraphy. One single continuous picture filling the vertical 9:16 frame edge to edge, no border, no panel, no watermark, no speech bubbles.'
FACE=' Every face is in complete black ink shadow: no eyes, no nose, no brows, no profile line, no features at all.'
LAY='The FIRST reference is a rough 3D sketch: use it only as the exact layout, camera angle, poses and positions, and replace its plain dolls and boxes completely with fully drawn people and a real room. '
FOX='the man from the reference in the long black overcoat (collar turned up, white shirt, slim black tie, short dark hair, full neat dark beard, charcoal trousers)'
TAR='the older man from the reference (knitted dark cap, short white and grey beard, dark wool cardigan over a light collared shirt)'
QW='a book wrapped in plain green cloth tied with thin string'
QO='an open hardback book with a plain dark red cover; the cover faces us, so its pages are never seen'
KIT='the same small old kitchen as in the reference, at night: teal walls, worn wooden cabinets, one warm hanging lamp'
PICS={
 'reach':(['lay_reach','foxback','kitchen'],LAY+f'The second reference is the man, the third is the kitchen. Picture: high camera near the ceiling looking down along a wooden wall shelf. {FOX} stands below at the right, seen from behind and above, his face turned fully away from us, both arms stretched up toward {QW} that lies on the highest shelf at the upper left. His two hands are just about to touch it. {KIT}. The green bundle and his hands catch the warm lamplight and are the brightest things in the picture. Exactly one man, exactly two hands with five fingers each.'),
 'pass':(['lay_pass','fox','tariq'],LAY+f'The second reference is the man in the coat, the third is the older man and the kitchen. Picture: across a wooden kitchen table at night under a low warm hanging lamp. On the left {TAR} sits at the table, hands on the table by a mug. On the right {FOX} stands beside him and holds {QO}, held out in both hands toward the seated man. A loose green cloth and a closed black notebook lie on the table. An empty wooden shelf on the teal wall. Exactly two men, exactly four hands with five fingers each.'),
 'tariq':(['lay_tariq','tariq'],LAY+f'The second reference is the man and the kitchen. Picture: low camera at table height looking up. {TAR} sits facing us behind the wooden table, framed from the waist up, one hand around a mug, the other resting on the table. High on the teal wall behind him, a wooden shelf with {QW}. A warm hanging lamp at the top right edge. Only his beard and closed lips are softly edged by dim amber light. Exactly one man, exactly two hands with five fingers each.'),
 'foxstand':(['lay_foxstand','fox','kitchen'],LAY+f'The second reference is the man, the third is the kitchen. Picture: low camera at table height looking up at {FOX}, who stands on the right side of the table, framed from the thighs up, turned slightly toward the left, one hand resting near the table. At the left edge, cropped by the frame, part of {QO}, held by one older hand in a dark wool sleeve. A loose green cloth lies on the table in front. {KIT}. Only his beard and closed lips are softly edged by dim amber light. His head is about a quarter of the picture width. Exactly one man, plus the one hand at the left edge.'),
 'unwrap':(['lay_unwrap','fox','kitchen'],LAY+f'The second reference is the man, the third is the kitchen. Picture: close view across the corner of the wooden table. {FOX} stands on the far side, framed from chest to thighs so his head is outside the frame. His left hand holds {QW} from below, his right hand has taken hold of the loose end of the string and is pulling it open. At the lower left edge a mug. Warm lamplight falls on the green cloth, his hands and the wood; teal shadow behind. Exactly two hands with five fingers each.'),
 'street':(['lay_street','street'],LAY+f'The second reference is the man and the street style. Picture: a narrow night street of dark brick houses, camera low behind him. {FOX} walks away from us on the right side of the wet pavement, seen fully from behind from head to shoes. On the left, a row of dark ground-floor windows going into the distance; inside each one, faintly lit, a high wooden shelf with one cloth-wrapped book. Wet ground reflects teal and a little amber light from one street lamp. The air is dry and clear: wet ground and reflections only, no falling rain, no white lines. Exactly one man.'),
}
EXTRA={'reach':' The room is full of real things: a cream enamel fridge with rounded corners, a brass kettle, hanging pans, spice jars, a folded checked dishcloth, a wall clock without numbers, cracked plaster with old green paint, worn floorboards. Muted colors: olive, walnut brown, brick red, ochre, deep teal. The coat has visible weave, folds and seams. The lamp light fades softly across the wall; very little solid black except his head.',
 'pass':' The room is full of real things: a steaming pot, hanging pans, spice jars, a bowl of oranges, a folded newspaper with no print, a patterned rug, a dark window with a plant, cracked plaster with old green paint. Muted colors: olive, walnut brown, brick red, ochre, deep teal. The cardigan shows its knit, the coat its weave and folds. The lamp light fades softly across the table and wall; very little solid black except the two faces.'}
EXTRA['tariq']=EXTRA['pass'].replace(', the coat its weave and folds','').replace('the two faces','the face')
def body(m,shot,rich=False,big=True):
    r,pr=PICS[shot]; p=(RICH if rich else STYLE)+pr+(EXTRA[shot] if rich else '')+FACE+TAIL; b={'prompt':p,'image_urls':[url(f'refs/{x}.jpg') for x in r],'num_images':1}
    W={'width':1440,'height':2560} if big else {'width':1088,'height':1920}
    if 'nano-banana' in m: b|={'aspect_ratio':'9:16','resolution':'2K' if big else '1K','output_format':'png'}
    elif 'flux-3.1' in m: b|={'aspect_ratio':'9:16','resolution':'2k' if big else '1k','output_format':'png'}; b.pop('num_images')
    elif 'seedream' in m or 'qwen' in m: b|={'image_size':W,'output_format':'png'}
    elif 'kling' in m: b|={'aspect_ratio':'9:16','resolution':'2K'}
    elif 'muse' in m: b|={'aspect_ratio':'9:16','output_format':'png'}
    elif 'gpt' in m: b|={'image_size':{'width':1152,'height':2048},'quality':'medium','output_format':'png'}
    return b
M={'nbpro':('fal-ai/nano-banana-pro/edit',1),'nb2_1k':('fal-ai/nano-banana-2/edit',0),'nb3':('google/nano-banana-3/edit',1),'nb3_1k':('google/nano-banana-3/edit',0),'flux31':('blackforestlabs/flux-3.1/edit-image',1),'flux31fast':('blackforestlabs/flux-3.1/fast/edit-image',1),'seedream55':('bytedance/seedream/v5.5/edit',1),'kling4':('kling/v4/image-to-image',1),'muse2':('meta/muse-image-2/edit',1),'qwen3':('alibaba/qwen-image-3/edit',0),'gpt26':('openai/gpt-image-2.6/flare/edit',1)}
def job(k,shot,t=1,rich=False):
    m,big=M[k]; out='setB/pictures' if rich else 'setA/pictures'
    return lambda: go(m,body(m,shot,rich,big),out,f'{shot}__{k}__t{t}',inputs={'refs':PICS[shot][0]},note=f'benchmark {"B" if rich else "A"} picture {shot} {k} take {t}')
def sheet(shot,out,rich=False,names=None,w=330):
    from PIL import Image,ImageDraw
    d='setB/pictures' if rich else 'setA/pictures'; F=sorted(q for q in Path(d).glob(f'{shot}__*') if q.suffix in('.png','.jpg','.webp')); 
    if names: F=[f for f in F if f.stem.split('__')[1] in names]
    h=w*16//9; c=min(6,len(F)); im=Image.new('RGB',(c*w,-(-len(F)//c)*(h+18))); dr=ImageDraw.Draw(im)
    for i,f in enumerate(F):
        a=Image.open(f).convert('RGB'); s=a.size; a.thumbnail((w,h)); x,y=i%c*w,i//c*(h+18); im.paste(a,(x,y+18)); dr.text((x+4,y+3),f'{f.stem} {s[0]}x{s[1]}',fill='white')
    im.save(out,quality=86)
if __name__=='__main__':   # pictures.py "shot,shot" "model,model" take [rich]
    s,k=sys.argv[1].split(','),sys.argv[2].split(','); k=list(M) if k==['all'] else k; r=len(sys.argv)>4
    many([job(x,y,int(sys.argv[3]),r) for y in s for x in k],12)
    for y in s: sheet(y,f'review/{"B" if r else "A"}_{y}.jpg',r)
