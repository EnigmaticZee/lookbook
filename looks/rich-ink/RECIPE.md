# Rich Ink

Ink with a richer world around Fox. About C$10.76 an episode. **The richness is free: it is only wording.** The small saving comes from HeyGen and the cheaper word check.

1. **Pictures:** Nano Banana Pro at 2K, C$0.21 each, same references as Ink. Two things change in the words:
   - the style line says "extremely rich painted detail and depth" and drops "heavy black ink shadows";
   - every scene lists **8 to 10 real, worn things that belong in that place** (`things=`), plus the muted colors olive, walnut brown, brick red, ochre and deep teal.
   - Kitchen: a steaming pot, hanging copper pans, spice jars, a bowl of oranges, a folded newspaper with no print, a patterned rug, a window with a plant and night rain falling outside (**name the weather in the window every time**: "a dark window" painted it solid black and lost the rain), cracked plaster with old green paint. The table is big and heavy and fills the lower part of the shot (creator, 25 Dec 2026).
   - Street: chipped brick, iron railings, drainpipes, a parked bicycle, steps, plants in pots, a striped shop awning, loose leaves on wet stone, steam from a grate.
   - **Dark version (not in use; kept as a reference):** on 25 Dec 2026 the creator compared both and chose the regular upgraded look for Episode 3. The dark one has deep black at the edges and one warm light in every scene. Only if he asks for it, use `picture(..., dark=True)`. Samples: `samples/dark/`, exact requests: `real calls/dark/`. Wide shots darkened on the first try. The talking shot needed a second, stronger one: "the walls are no longer lit, they fall off quickly into deep teal-black shadow; the outer third on every side is solid black ink". Judge each picture at phone size.
2. **Motion:** Seedance 1.5 Pro at 720p, C$0.18 for 5 seconds, the same as Ink.
3. **Talking:** HeyGen Avatar 6 Turbo, C$0.071 a second, rounded up to whole seconds. No fake captions in any test. Its weak spot is a badly drawn hand (1 of 6 judged clips needed a remake). If it fails twice on a shot, use Kling Avatar for that one. *Approved with this look, 25 Dec 2026.*
4. **Finish:** the same edit as Ink. No grade and no grain.

**Not tested yet:** Fox speaking, and his inner-voice look, in this style. Make those two shots first.

## True for every look

- **Voices (creator, 25 Dec 2026): Fox stays on ElevenLabs v3,** voice Chris, stability 0.5, exactly as in Episodes 1 to 6. **Every other character uses ElevenLabs v4,** stability 0.5 (Tariq is Bill). v4 comes out 5 to 11 dB quieter than v3, so match the loudness in the mix. Fox moves to v4 only when it can carry his exact v3 sound. Write Arabic words in Arabic letters inside the line.
- **Word check:** Scribe v2 (`fal-ai/elevenlabs/speech-to-text/scribe-v2`), one take at a time.
- **Sounds:** Sound Effects v2 (or v3, same price; pick by ear). No music.
- **Heads:** a person seen from behind often comes out half side-on, with a nose showing. Fix it with one paid edit: "Change only the head: he now looks straight away from us, only the back of his head shows. Keep everything else exactly the same."
- **Motion:** ask for one small action. Lifting a mug to the mouth turned the head and showed a nose in every model. Keep the head still, or give the clip the same first and last picture (`end=`). Zoom in on the head across the whole clip before using it.
- **No 3D sketch as the first reference** with Nano Banana Pro: it copied or ignored it.
