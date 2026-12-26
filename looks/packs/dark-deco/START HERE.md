# Dark Deco

Flat 1990s cel animation: big angular shapes, one hard black shadow, tall deco towers growing out of pure black, one deep red.

**Price:** about C$7.50 a minute at 720p, C$8.50 with 1080p on key shots, C$11 all 1080p, C$15 with Kling, normal redos included. Prices were checked in December 2026, so look again before a big job.

## For the person

Give this whole folder to your AI agent and say: **"Read START HERE.md and make my scene in this look."** You need your own fal.ai account and key. The agent shows you each price before it spends anything.

## For the agent

1. Look at `samples/` first. That is the target.
2. Ask what the scene is, who is in it, and for a picture of the character if there is one. The man in `inputs/` is our character: use him only to repeat our tests, never in someone else's story.
3. Install what you need: `pip install fal-client numpy opencv-python`, plus ffmpeg. Put the fal.ai key in the `FAL_KEY` environment variable. Never print it or write it to a file.
4. Build each request with `make.py`. It adds the exact words and settings of this look. **Without `--go` it sends nothing** and shows the request and its price. Show the person the price and wait for a yes before you add `--go`.
5. Look at every picture at full size and at phone size before you animate it. A fault in the picture is still there in the clip.

```bash
# a new picture
python3 make.py picture --indoor --scene "A bare laundromat at night, seen from the far corner. One man sits alone on the bench, seen from behind." --who "tall, short grey hair, long dark raincoat" --ref "my character.jpg"

# the same, with a rough blurred sketch or photo that sets the camera and where things go
python3 make.py picture --indoor --scene "..." --who "..." --ref "my character.jpg" --layout "rough layout.jpg"

# make it move: one small action
python3 make.py motion --start picture.png --action "He turns one page. Rain runs down the window." --seconds 5
python3 make.py motion --start picture.png --action "..." --quality 1080p     # or annex, which is Kling v3

# the last step, free
python3 finish.py motion.mp4 finished.mp4 indoor
```

To repeat one of our samples exactly, run `python3 make.py list`, then `python3 make.py repeat "NAME"`. You will get the same style and scene, not the same pixels: these models never give the same picture twice.

## Settings

| Step | Tool on fal.ai | Settings |
| --- | --- | --- |
| Picture | `fal-ai/nano-banana-pro/edit` with pictures attached, `fal-ai/nano-banana-pro` with words only | 2K, 9:16, png |
| Motion, 720p (default) | `fal-ai/bytedance/seedance/v1.5/pro/image-to-video` | aspect_ratio 9:16, resolution 720p, camera_fixed true, generate_audio false |
| Motion, 1080p | `fal-ai/bytedance/seedance/v1.5/pro/image-to-video` | aspect_ratio 9:16, resolution 1080p, camera_fixed true, generate_audio false |
| Motion, annex | `fal-ai/kling-video/v3/standard/image-to-video` | generate_audio false, cfg_scale 0.5, plus a list of things to avoid |
| Finish, plain | `finish.py` | fps 24, push 1 to 1 |
| Finish, indoor | `finish.py` | fps 24, push 1 to 1.03, flicker true, glow 0.55, grain 0.012, soft grain true |
| Finish, outdoor | `finish.py` | fps 24, push 1 to 1.03, flicker true, glow 0.55, grain 0.012, soft grain true, weather rain, weather strength 1.0 |

The exact words are in `settings.json`, and every real request is in `requests/`.

## What we learned

- Use `--indoor` for every room. Without it the style words put a skyline inside the room.
- The first try from words alone gave extra hands and a cropped monitor. A flat, blurry layout picture as the first attachment fixed both: see "picture hands 2 used" and "picture room 2 used", and the layout files in `inputs/`.
- The flat drawing survived all three motion settings, with no shading added. The 1080p walk added orange windows at the edges, and Kling added a street lamp.
- The final pictures had small touch-ups by hand. The motion requests start from those finished versions.
- Paint screens blank and add real screen content in the edit. The screens in our room samples were added that way, so your clips will show blank ones.
- **If your character comes out wearing our man's clothes,** say his own clothes and build in both `--who` and `--scene`. The style words were written around a tall man in a black coat, and they allow no yellow or brown.
- The sample clips are saved at 720 by 1280 to keep the download small. The names say which quality the motion tool was set to.
- Faces are hidden in shadow on purpose. `--show-faces` removes those words. **We never tested open faces.**
- For new scenes, `make.py` joins the tested words into one template and attaches our style frame. Those exact sentences were tested, but that joined order was not, so judge the first picture before you make more.
- Talking shots and voices were **not tested** in this look.
- In our price for "1080p on key shots", the walk is 1080p and the other two are 720p, all with the finish.

## What's in the folder

- `samples/`: finished results
- `requests/`: every real request, word for word
- `inputs/`: the pictures those requests used
- `settings.json`: words, models, settings, prices
- `make.py` and `finish.py`: the tools above
