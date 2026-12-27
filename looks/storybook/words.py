"""The Storybook look: its words, the four price options, and the guide inside every download. From the storytelling test of 25 December 2026."""
ART = ("Use the {nth} attached picture (the man by the window) as the exact art standard: the same painted gouache rendering, the same way the person sits inside the scene's light and color, soft shading on skin and cloth, thin colored outlines that melt into the shading, contact shadows, muted color. Copy its art and blending only, not its man, room or night. Gentle classic 1970s Japanese television anime feeling. The figures share the light, haze, texture and color of the place and never look like cut-outs on top. Vertical 9:16 upright, full-bleed, no text, no border.\n\n")
MOVE = 'Gentle hand-painted 1970s television anime motion. The painted art, light and colors stay exactly the same. The camera is completely still. No new people, animals or objects appear. '
NB, N2, SDR = 'fal-ai/nano-banana-pro/edit', 'google/nano-banana-2.1/edit', 'fal-ai/bytedance/seedream/v4.5/edit'
S15, S1F = 'fal-ai/bytedance/seedance/v1.5/pro/image-to-video', 'fal-ai/bytedance/seedance/v1/pro/fast/image-to-video'
V4, FX = 'elevenlabs/tts/eleven-v4', 'fal-ai/elevenlabs/sound-effects/v2'
USD = {NB: (.15, 'picture'), N2: (.065, 'picture'), SDR: (.04, 'picture'), S15 + ' 480p': (.01153, 'second'), S15 + ' 720p': (.0259, 'second'), S1F + ' 480p': (.0096, 'second'), V4: (.08, '1,000 letters'), FX: (.002, 'second of sound')}
SCENES = {'walk': 'The mountain walk', 'crowd': 'Faces by the fire', 'desert': 'The desert light', 'camp': 'Under the stars'}
PICK = 'C'
LABEL = {'C': 'Recommended', 'D': 'Alternative', 'A': 'Second choice'}  # creator, 26 Dec 2026
# price: a new 5 to 6 minute film with normal redos, in Canadian dollars: pictures, motion, voice and sound
OPT = {
 'A': {'title': 'Richest', 'price': 12.50, 'parts': (7.45, 4.05, 1.00), 'painter': 'Nano Banana Pro', 'mover': 'Seedance 1.5 Pro', 'pic': NB, 'mot': S15, 'reqs': 'A', 'what': 'The deepest places and light.', 'saw': 'Followed the scene best: a real mountain path, a deep canyon, a full night sky.'},
 'B': {'title': 'Cheaper painter', 'price': 8.30, 'parts': (3.25, 4.05, 1.00), 'painter': 'Nano Banana 2.1', 'mover': 'Seedance 1.5 Pro', 'pic': N2, 'mot': S15, 'reqs': 'BC', 'what': 'People still blend in well, for a third less.', 'saw': 'Kept the girl and her father the same in both scenes. It painted a forest when we asked for a mountain path.'},
 'C': {'title': 'Cheaper motion too', 'price': 7.60, 'parts': (3.25, 3.35, 1.00), 'painter': 'Nano Banana 2.1', 'mover': 'Seedance 1 Pro Fast', 'pic': N2, 'mot': S1F, 'reqs': 'BC', 'what': 'The same pictures as B, with cheaper motion.', 'saw': 'The walk moves forward a little less than in B. In the crowd, one woman changes her pose and her headscarf.'},
 'D': {'title': 'Cheapest', 'price': 6.40, 'parts': (2.00, 3.35, 1.00), 'painter': 'Seedream 4.5', 'mover': 'Seedance 1 Pro Fast', 'pic': SDR, 'mot': S1F, 'reqs': 'D', 'what': 'Bright, and the closest to a cartoon.', 'saw': "Less careful: some of the girl's hair shows, the father lost his shoes, and we cropped a stray man out of the crowd scene."}}
key = lambda o: f'storybook-{o.lower()}'
name = lambda o: f'Storybook {o}, {OPT[o]["title"]}'
def settings(o):
    p = OPT[o]; size = {'num_images': 1, 'image_size': {'width': 1440, 'height': 2560}} if p['pic'] == SDR else {'num_images': 1, 'aspect_ratio': '9:16', 'resolution': '2K', 'output_format': 'png'}
    m = {'aspect_ratio': '9:16', 'resolution': '480p', 'camera_fixed': True} | ({'generate_audio': False} if p['mot'] == S15 else {}); use = [p['pic'], p['mot'] + ' 480p', V4, FX] + ([S15 + ' 720p'] if o == 'A' else [])
    return {'look': name(o), 'price': f'about C${p["price"]:.2f} for a 5 to 6 minute film, normal redos included',
            'picture': {'model_with_refs': p['pic'], 'model_text_only': p['pic'], 'template': ART.replace('{nth}', 'LAST') + '{scene}{who}{things}', 'who': ' The other attached picture shows {who}; keep them identical.', 'things': ' The place holds: {things}.', 'style_ref': 'inputs/style frame.jpg', 'settings': size},
            'motion': {'default': '480p', 'quality': {'480p': {'model': p['mot'], 'start_field': 'image_url', 'min_seconds': 4, 'keep_camera': True, 'settings': m}}, 'locked': MOVE + '{action}', 'moving': MOVE + '{action}'},
            'voice': {'models': {'*': V4}, 'default_voice': 'Brian', 'settings': {'stability': .5}},
            'finish': {'sharpen': .55, 'sharpen_radius': 1.6, 'grain': 6, 'fps': 24}, 'prices_usd': {k: {'usd': USD[k][0], 'per': USD[k][1]} for k in use}}
def guide(o):
    p = OPT[o]; s = settings(o); st = ', '.join(f'{a} {str(b).lower()}' for a, b in s['motion']['quality']['480p']['settings'].items())
    return f'''# {name(o)}

A hand-painted storybook look: gouache landscapes, soft light and gentle 1970s animation, with a narrator and no talking on screen. {p["what"]}

**This download is one of four price options{", and our label for it is " + LABEL[o] if o in LABEL else ""}.** The others are on https://enigmaticzee.github.io/lookbook/storybook/

**Price:** {s["price"]}. Prices were checked in December 2026, so look again before a big job.

## For the person

Give this whole folder to your AI agent and say: **"Read START HERE.md and make my story in this look."** You need your own fal.ai account and key. The agent shows you each price before it spends anything.

## For the agent

1. Look at `samples/` first. `sample with narrator.mp4` is the target.
2. Ask for the story, who is in it, and how long it should be. The people in `inputs/` are ours: use them only to repeat our tests, never in someone else's story. `style frame.jpg` is different: `make.py` attaches it to every picture, because it carries the art style.
3. Install what you need: `pip install fal-client numpy opencv-python`, plus ffmpeg. Put the fal.ai key in the `FAL_KEY` environment variable. Never print it or write it to a file.
4. Build each request with `make.py`. **Without `--go` it sends nothing** and shows the request and its price. Show the person the price and wait for a yes before you add `--go`.
5. Get one picture of each main character and each place approved before you paint the rest. Repaints were our biggest waste.

```bash
# a character's first picture
python3 make.py picture --scene "A fisherman of about 60 with a grey beard and a brown wool coat mends a net on a quiet stone pier at dawn. Seen from the front, full figure."

# the same person again, from the approved picture
python3 make.py picture --scene "Evening in a small harbor kitchen. The same man pours tea by the window." --who "the same man" --ref "fisherman.png"

# make it move
python3 make.py motion --start picture.png --action "He pulls the thread through and blinks. The water ripples and the net sways." --seconds 5

# the narrator
python3 make.py voice --text "[deep, warm old grandfather telling a story, unhurried] He had waited years for this morning."

# the last step, free: sharpen, enlarge and add film grain
python3 finish.py motion.mp4 finished.mp4
```

To repeat one of our samples, run `python3 make.py list`, then `python3 make.py repeat "NAME"`. You will get the same style and scene, not the same pixels: these models never give the same picture twice.

## Settings

| Step | Tool on fal.ai | Settings |
| --- | --- | --- |
| Picture | `{p["pic"]}` | {"1440 by 2560" if p["pic"] == SDR else "2K, 9:16, png"}, with the style frame attached |
| Motion | `{p["mot"]}` | {st} |
| Voice | `{V4}` | voice Brian, stability 0.5 |
| Sound effects | `{FX}` | prompt influence 0.5, always "no music" |
| Finish | `finish.py` | enlarged to 1080 by 1920, sharpen 0.55, light film grain |

The exact words are in `settings.json`, and every real request is in `requests/`.

## What we learned

- **One approved picture carries the style.** Words alone gave people who looked like cut-outs laid on a painting. Attaching the style frame fixed it.
- **Attach the approved picture of a character every time that character returns.**
- **Say what must not be there.** "NO forest and NO trees near them" was needed to get an open mountain path. A barren desert needed "absolutely no tree, bush, grass, plant".
- **Every shot moves, but only a little:** a blink, a small step, wind, dust, water. Ask for "mouth closed", because the narrator does the talking.
- **Keep the camera still** and say so in the words as well as in the setting.
{"- **This painter repeats its own camera angles.** In a full film, several desert scenes came out almost alike. Ask for a new angle in plain words." + chr(10) if p["pic"] == N2 else ""}- 480p motion is soft on a big screen. It is fine on a phone. The tools go up to 720p and 1080p, but we never compared those in this look.
- **The narrator repeats phrases now and then.** Check every line against the script. We wrote Arabic names in Arabic letters inside the English line so they are said correctly.
{"- **Two of our samples, the walk and the desert, were made at 720p,** and the other two at 480p. The price is for 480p." + chr(10) if o == "A" else ""}- The desert start picture was toned down in code before it was animated: warmer, and less white.
- **The figure of light** in the desert sample was added in code after the motion, and was never painted. It stands for a holy person who is never drawn. To add one: `python3 finish.py motion.mp4 finished.mp4 --light 0.5 0.9 0.24`, which is the foot point from the left and from the top, then the height, each as a part of the picture.
- For new scenes, `make.py` puts your own picture first and the style frame last. In our tests the style frame came first. Judge the first picture before you make more.
- Each option was tried **once, on four scenes**. A finished six-minute film was made with A and with C, never with B or D.

## What's in the folder

- `samples/`: the four finished scenes, and all four together with the narrator
- `requests/`: every real request, word for word
- `inputs/`: the pictures those requests used
- `settings.json`: words, models, settings, prices
- `make.py` and `finish.py`: the tools above
'''
