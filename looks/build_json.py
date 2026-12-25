"""Writes looks.json from the wording and settings really used on 25 Dec 2026. Edit here, then run."""
import json; from pathlib import Path
BLOCK = 'modern noir graphic novel illustration, detailed ink linework with fine cross-hatching and textured brushwork, painterly digital colour, dramatic chiaroscuro, '
CUR = BLOCK + 'deep teal-blue shadows, warm sodium-amber lamplight, heavy black ink shadows, cinematic composition, rich detail, present day. '
UPG = BLOCK + 'deep teal-blue shadows, warm amber lamplight, cinematic composition, extremely rich painted detail and depth, present day. '
ANX = BLOCK + 'deep teal-blue night shadows, warm sodium-amber lamplight, wet glistening surfaces with glowing reflections, cinematic composition, rich detail, present day, '
TAIL = ' No readable text, no letters, no signs, no logos, no Arabic writing, no calligraphy. One single continuous picture filling the vertical 9:16 frame edge to edge, no border, no panel, no watermark, no speech bubbles.'
ATAIL = ' Completely clear air: no painted rain streaks. vertical 9:16 frame, full-bleed artwork edge to edge, no text, no letters, no numbers, no signs, no logos, no watermark, no border, no panel frame, no speech bubbles'
NB = {'model_with_refs': 'fal-ai/nano-banana-pro/edit', 'model_text_only': 'fal-ai/nano-banana-pro'}
pic = lambda head, things, tail, need: NB | {'head': head, 'things': things, 'tail': tail, 'needs_things': need}
KEEP = 'Keep the painted ink graphic novel style exactly. '
SD = lambda res, head, locked, tail: {'model': 'fal-ai/bytedance/seedance/v1.5/pro/image-to-video', 'head': head, 'locked': locked, 'tail': tail, 'start_field': 'image_url', 'min_seconds': 4,
      'settings': {'aspect_ratio': '9:16', 'resolution': res, 'camera_fixed': True, 'generate_audio': False}}
LENS = KEEP + 'Hidden faces stay solid black shadow. No new people, no text. '; PUSH = 'Static camera, very slow push in. Clear air.'
KL = {'model': 'fal-ai/kling-video/v3/standard/image-to-video', 'head': KEEP, 'locked': '', 'tail': PUSH, 'start_field': 'start_image_url', 'min_seconds': 3,
      'settings': {'generate_audio': False, 'negative_prompt': 'morphing, warped face, extra fingers, extra hands, extra people, text, letters, captions, rain streaks indoors, smile, turning head, face, profile', 'cfg_scale': .5}}
FACE = 'He speaks calmly and quietly, serious, never smiling. His face above the mouth stays in complete black shadow: no eyes, no nose. Only his lips and beard move, lips dim, dark mouth, no teeth. His body is alive: his shoulders shift a little. Hands keep five normal fingers and stay low, near the table, never near his face. Locked camera, painted ink style kept exactly. No text, no letters, no subtitles, no caption bar, no black bar. '
AT = ', natural small head movement, hands stay low, grave, no smile, no camera movement, clear dry air, no captions. The upper half of his face stays solid black shadow: no eyes, no nose'
KA = lambda h, t: {'model': 'fal-ai/kling-video/ai-avatar/v2/standard', 'prompt_field': 'prompt', 'head': h, 'tail': t, 'settings': {}}
HG = lambda h, t: {'model': 'heygen/avatar-6/turbo/image-to-video', 'prompt_field': 'motion_prompt', 'head': h, 'tail': t, 'settings': {'motion_expressiveness': 'less', 'resolution': '1080p'}}
V4 = {'model': 'elevenlabs/tts/eleven-v4', 'fox_model': 'fal-ai/elevenlabs/tts/eleven-v3', 'settings': {'stability': .5, 'output_format': 'mp3_44100_192'}}
THINGS = 'The place is full of real things: {things}. Muted colors: olive, walnut brown, brick red, ochre, deep teal. Clothes show their weave, folds and seams. The lamp light fades softly across the surfaces; very little solid black except the faces.'
LF = 'Our own edit: no color grade, no grain, slow zoom up to about 1.05, weather.py for rain outdoors'
AF = 'StudioKit episode_render.py: clips slowed to 0.8 speed, push 1.00 to 1.03, grade day or night, drizzle outdoors, film grain'
D = {'order': ['ink', 'rich-ink', 'cheaper-annex', 'annex'], 'face_rule': ' Every face is in complete black ink shadow: no eyes, no nose, no brows, no profile line, no features at all.',
 'ink': {'name': 'Ink', 'cost_cad': 11.25, 'what': 'How the Episode 2 remake was made: strong black ink shadows, simple rooms, teal and amber.', 'picture': pic(CUR, '', TAIL, False), 'motion': SD('720p', LENS, 'Locked camera. ', ''), 'talk': KA(FACE, ''), 'voice': V4, 'finish': LF},
 'rich-ink': {'name': 'Rich Ink', 'cost_cad': 10.76, 'what': 'Still The Lens, but every place is full of real, worn things. Bright enough for a phone.', 'picture': pic(UPG, THINGS, TAIL, True), 'motion': SD('720p', LENS, 'Locked camera. ', ''), 'talk': HG(FACE, ''), 'voice': V4, 'finish': LF},
 'cheaper-annex': {'name': 'Cheaper Annex', 'cost_cad': 13.47, 'what': 'The Annex pictures and finish, with steadier, cheaper motion.', 'picture': pic(ANX, 'Real things everywhere: {things}.', ATAIL, True), 'motion': SD('1080p', KEEP, '', PUSH), 'talk': HG('', AT), 'voice': V4, 'finish': AF},
 'annex': {'name': 'Annex', 'cost_cad': 16.89, 'what': 'Top tier: made the way The Annex itself is shot and produced.', 'picture': pic(ANX, 'Real things everywhere: {things}.', ATAIL, True), 'motion': KL, 'talk': KA('', AT), 'voice': V4, 'finish': AF}}
D['cheaper-annex']['motion']['settings']['camera_fixed'] = False
for k, s in (('ink', 'Ink look'), ('rich-ink', 'Upgraded look'), ('cheaper-annex', 'Cheaper Annex'), ('annex', 'Annex (top tier)')): D[k]['say'] = s   # the creator's own words
D['dark'] = {'warm amber lamplight, cinematic': 'one warm amber light source, heavy black ink shadows around the figure and the edges of the frame, cinematic',
  'The lamp light fades softly across the surfaces; very little solid black except the faces.': 'One warm light falls on the people and what matters; it fades into deep black toward the edges, and the real things stay readable in the half light.'}
Path(__file__).with_name('looks.json').write_text(json.dumps(D, indent=1, ensure_ascii=False)); print('looks.json written')
