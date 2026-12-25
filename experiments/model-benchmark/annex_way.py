"""The Annex's own method: its locked style block word for word (only the year changed), text only at 2K, clear air (rain is added in the edit), its Kling settings and motion wording."""
from three_way import *
HEAD='modern noir graphic novel illustration, detailed ink linework with fine cross-hatching and textured brushwork, painterly digital colour, dramatic chiaroscuro, deep teal-blue night shadows, warm sodium-amber lamplight, wet glistening surfaces with glowing reflections, cinematic composition, rich detail, present day, '
END=' Completely clear air: no painted rain streaks. vertical 9:16 frame, full-bleed artwork edge to edge, no text, no letters, no numbers, no signs, no logos, no watermark, no border, no panel frame, no speech bubbles'
FX='a man in his late twenties in a long black overcoat with the collar turned up, charcoal trousers and black shoes, short dark hair'
TQ='a tired heavy-shouldered man in his sixties in a knitted dark cap and a worn dark wool cardigan over a light collared shirt, short white and grey beard'
A={
 'walk':f'a narrow old city street at night just after rain: brick houses, small closed shops with striped awnings, iron railings, a parked bicycle, stacked crates, a glowing street lamp, warm light spilling from one shop window across the wet stone. {FX} walks away from us down the middle of the street, seen from directly behind from head to shoes. We see only the back of his head, straight on, hair and raised collar, no part of his face. Exactly one person.',
 'mug':f'a small, old, lived-in family kitchen at night, crowded with real things: worn amber wooden cabinets, copper pans, spice jars, an enamel kettle on the stove, folded dishcloths, oranges in a bowl, a dark window over the sink with cold teal night outside, a hanging lamp pouring warm light on a scratched wooden table. {TQ} sits at the table in the foreground, seen from directly behind, one hand around a mug on the table, facing an empty chair across from him. We see only the back of his cap and his shoulders, no part of his face. Exactly one person, two hands at most.',
 'speak':f'medium shot at table height in a small, old, lived-in family kitchen at night: worn amber wooden cabinets, copper pans, spice jars, an enamel kettle on the stove, a dark window with cold teal night outside, warm lamplight from the left raking across the room. {TQ} sits facing us behind a scratched wooden table, framed from the waist up, one hand around a steaming mug, the other resting on the wood. The lamp lights his cap, cardigan, hands and beard with warm amber, but the whole upper half of his face under the cap is solid black shadow: no eyes, no nose, no brows, no cheeks; only his beard and closed lips show dimly. Exactly one person, exactly two hands with five fingers each.'}
def ap(s,t):
    b={'prompt':HEAD+A[s]+END,'num_images':1,'aspect_ratio':'9:16','resolution':'2K','output_format':'png'}
    return lambda: go('fal-ai/nano-banana-pro',b,'three/pictures',f'{s}__annex__t{t}',note=f'three-way picture the Annex way {s} take {t}')
if __name__=='__main__':
    P.setdefault('fal-ai/nano-banana-pro',lambda b:.15)
    many([ap(s,t) for s in A for t in(1,2)],6)
    from PIL import Image
    F=sorted(Path('three/pictures').glob('*annex__t?.png')); im=Image.new('RGB',(6*330,587))
    for i,f in enumerate(F): im.paste(Image.open(f).convert('RGB').resize((330,587)),(i*330,0))
    im.save('review/tmp/annexp.jpg'); print([f.stem for f in F])
