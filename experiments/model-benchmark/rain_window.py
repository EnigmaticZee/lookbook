import bench
from pathlib import Path
O='three/pictures'; P=("Change only the glass of the window: outside it is a dark deep-blue night with clear heavy rain falling, many fine pale slanted rain streaks and small drops running down the glass, faint teal glow. "
"The plant stays on the sill in front of the glass. Keep everything else exactly the same: the man and his cap, the back of his head, his hand and mug, the lamp, the shelf, the pans, the steam, the newspaper, the furniture, the light, the framing and the painted ink style. No rain inside the room. No letters.")
if __name__=='__main__':
    u=bench.url(str(next(Path(O).glob('mug__rich__t2_fix.[pj][np]g'))))
    bench.many([lambda t=t: bench.go('fal-ai/nano-banana-pro/edit',{'prompt':P,'image_urls':[u],'num_images':1,'aspect_ratio':'9:16','resolution':'2K','output_format':'png'},O,f'mug__rich__rain{t}') for t in (1,)])
