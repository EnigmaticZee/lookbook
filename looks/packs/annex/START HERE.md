# Annex

The top tier: the same pictures and finish as Cheaper Annex, with Kling for motion and talking.

**Price:** about C$16.89 for an 83-second episode of 17 shots, normal redos included. Prices were checked in December 2026, so look again before a big job.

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
python3 make.py picture --scene "A small tailor's shop at night. The man sits at the sewing machine, seen from behind." --things "bolts of olive cloth, a brass lamp, chalk, a tin of buttons, a worn tape measure, brown paper patterns, a wooden stool, a tiled floor" --ref "my character.jpg"

# make it move: one small action
python3 make.py motion --start picture.png --action "He turns one page. Rain runs down the window." --seconds 5

# a spoken line, then the mouth moving with it. Use a picture that faces us, with the mouth in view
python3 make.py voice --text "[tired, low] I closed the shop for good." --voice Bill
python3 make.py talk --start picture.png --audio voice.mp3 --action "He lifts one hand a little, then rests it."

# the last step, free
python3 finish.py motion.mp4 finished.mp4 indoor
```

To repeat one of our samples exactly, run `python3 make.py list`, then `python3 make.py repeat "NAME"`. You will get the same style and scene, not the same pixels: these models never give the same picture twice.

## Settings

| Step | Tool on fal.ai | Settings |
| --- | --- | --- |
| Picture | `fal-ai/nano-banana-pro/edit` with pictures attached, `fal-ai/nano-banana-pro` with words only | 2K, 9:16, png |
| Motion, standard | `fal-ai/kling-video/v3/standard/image-to-video` | generate_audio false, cfg_scale 0.5, plus a list of things to avoid |
| Talking | `fal-ai/kling-video/ai-avatar/v2/standard` | its defaults |
| Voice | `elevenlabs/tts/eleven-v4`; `fal-ai/elevenlabs/tts/eleven-v3` for the lead, voice Chris | stability 0.5 |
| Finish, indoor | `finish.py` | fps 30, speed 0.8, push 1 to 1.03, ease true, grain 0.02, grade day |
| Finish, outdoor | `finish.py` | fps 30, speed 0.8, push 1 to 1.03, ease true, grain 0.02, grade night, weather drizzle |
| Finish, talking | `finish.py` | fps 30, push 1 to 1.03, ease true, grain 0.02, grade day |

If you attach a picture with `--ref`, say what it is for inside `--scene`, as our own requests do: "The man from the reference, in his long black coat, ...".

The exact words are in `settings.json`, and every real request is in `requests/`.

## What we learned

- **Words make the look.** The style words stay the same in every picture. Only the scene changes.
- **Name 8 to 10 real, worn things that belong in the place.** That is where the richness comes from, and it costs nothing.
- **Paint new places and people from words only.** It gives the deepest ink. Make later views of the same place by editing the approved picture.
- **Ask for clear air and add the rain in the finish,** so it moves and matches.
- The night grade is dark on a phone. Check it small.
- **Say what the weather is in every window.** "A dark window" came out solid black.
- **From behind often comes out half side-on.** One edit fixes it: "Change only the head: he now looks straight away from us, only the back of his head shows. Keep everything else exactly the same."
- **One small action per clip.** To keep a head still during a tiny action, give the same picture as `--start` and `--end`. Leave out `--end` when something must stay changed, such as a turned page. Kling was only tested without an end picture.
- Every face here is hidden in black shadow on purpose. To show faces, add `--show-faces`, and take the shadow lines out of `motion` and `talk` in `settings.json`. **We never tested open faces.**
- Kling Avatar often burns in fake captions near the bottom, even when told not to. Crop or paint them out.
- Voice V4 comes out quieter than V3. Match them for free: `ffmpeg -i voice.mp3 -af loudnorm=I=-16:TP=-1.5 voice_even.mp3`.
- **A talking shot needs its own picture:** facing us, with the lips and beard dimly visible under the shadow. A picture from behind cannot talk. Copy the way "picture speaking" in `requests/` describes it. The talking words expect a bearded man at a table, so change them in `settings.json` for anyone else.

## What's in the folder

- `samples/`: finished results
- `requests/`: every real request, word for word
- `inputs/`: the pictures and sound those requests used
- `settings.json`: words, models, settings, prices
- `make.py` and `finish.py`: the tools above
