# Dark Neon Ink

A hand-inked graphic novel in teal and magenta neon, with heavy black shadows.

**Price:** about C$0.21 a picture. Only still pictures were tested. Prices were checked in December 2026, so look again before a big job.

## For the person

Give this whole folder to your AI agent and say: **"Read START HERE.md and make my scene in this look."** You need your own fal.ai account and key. The agent shows you each price before it spends anything.

## For the agent

1. Look at `samples/` first. That is the target.
2. Ask what the scene is, who is in it, and for a picture of the character if there is one. The man in `inputs/` is our character: use him only to repeat our tests, never in someone else's story.
3. Install what you need: `pip install fal-client`. Put the fal.ai key in the `FAL_KEY` environment variable. Never print it or write it to a file.
4. Build each request with `make.py`. It adds the exact words and settings of this look. **Without `--go` it sends nothing** and shows the request and its price. Show the person the price and wait for a yes before you add `--go`.
5. Look at every picture at full size and at phone size before you animate it. A fault in the picture is still there in the clip.

```bash
# a new picture
python3 make.py picture --scene "He crosses an empty footbridge at night, full body in frame." --who "tall, short grey hair, long dark raincoat" --ref "my character.jpg"
```

To repeat one of our samples exactly, run `python3 make.py list`, then `python3 make.py repeat "NAME"`. You will get the same style and scene, not the same pixels: these models never give the same picture twice.

## Settings

| Step | Tool on fal.ai | Settings |
| --- | --- | --- |
| Picture | `fal-ai/nano-banana-pro/edit` with pictures attached, `fal-ai/nano-banana-pro` with words only | 2K, 9:16, png |

The exact words are in `settings.json`, and every real request is in `requests/`.

## What we learned

- The sample had small free touch-ups afterwards: darker people at the sides and a leftover yellow removed.
- **One picture was tested, never motion.** Treat it as a promising start, not a proven look.
- `make.py` uses the tested style words with the scene opened up for your own, so judge the first picture before you make more.

## What's in the folder

- `samples/`: finished results
- `requests/`: every real request, word for word
- `inputs/`: the pictures those requests used
- `settings.json`: words, models, settings, prices
- `make.py`: the tool above
