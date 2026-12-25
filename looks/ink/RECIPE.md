# Ink

How the Episode 2 remake was made. About C$11.25 an episode.

1. **Pictures:** Nano Banana Pro at 2K, C$0.21 each, with the character and the place as references. The fixed style words include "heavy black ink shadows". Rooms stay simple.
2. **Motion:** Seedance 1.5 Pro at 720p, C$0.18 for 5 seconds, sound off, camera locked.
3. **Talking:** Kling Avatar v2 Standard, about C$0.08 a second. It often burns fake lettering near the bottom, even when told not to. Clean it free with `../StudioKit/tools/untext.py in.mp4 out.mp4 0.86 0.97` (the first frame must be clean there), or the `patch` and `unletter` functions in `episodes/ep02-redo/cut/final.py`.
4. **Finish:** our own edit (`episodes/ep02-redo/cut/final.py`): no color grade, no grain, slow zoom up to about 1.05, `tools/weather.py` for rain outdoors, captions in Avenir Next.

## True for every look

- **Voices (creator, 25 Dec 2026): Fox stays on ElevenLabs v3,** voice Chris, stability 0.5, exactly as in Episodes 1 to 6. **Every other character uses ElevenLabs v4,** stability 0.5 (Tariq is Bill). v4 comes out 5 to 11 dB quieter than v3, so match the loudness in the mix. Fox moves to v4 only when it can carry his exact v3 sound. Write Arabic words in Arabic letters inside the line.
- **Word check:** Scribe v2 (`fal-ai/elevenlabs/speech-to-text/scribe-v2`), one take at a time.
- **Sounds:** Sound Effects v2 (or v3, same price; pick by ear). No music.
- **Heads:** a person seen from behind often comes out half side-on, with a nose showing. Fix it with one paid edit: "Change only the head: he now looks straight away from us, only the back of his head shows. Keep everything else exactly the same."
- **Motion:** ask for one small action. Lifting a mug to the mouth turned the head and showed a nose in every model. Keep the head still, or give the clip the same first and last picture (`end=`). Zoom in on the head across the whole clip before using it.
- **No 3D sketch as the first reference** with Nano Banana Pro: it copied or ignored it.
