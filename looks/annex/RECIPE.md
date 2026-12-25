# Annex

Top tier: the way The Annex itself is shot and produced. About C$16.89 an episode.

1. **Pictures:** Nano Banana Pro at 2K, C$0.21 each.
   - **New places and people are painted from words only, with no reference picture.** This is The Annex's locked method and gives the deepest ink and light. Later shots of the same place are edited from the approved picture: "Painted-noir graphic-novel style exactly as in the image. A completely new view of the same ...".
   - The fixed words are The Annex's own locked style block (`../TheAnnex/library/style/style-block.md`), with "1987" changed to "present day" and the falling rain taken out. Rain is added in the edit, and the picture asks for completely clear air.
   - Describe a crowded, lived-in place: worn amber wooden cabinets, copper pans, spice jars, an enamel kettle, folded dishcloths, a lamp pouring warm light on a scratched table, cold teal night in the window.
   - Fox's own reference must be used once he can be recognized from the front, so that he stays Fox.
2. **Motion:** Kling v3 Standard, C$0.60 for 5 seconds, `cfg_scale` 0.5, with The Annex's list of things to avoid. One small action, ending with "Static camera, very slow push in." Watch for a walking person shrinking too fast and a shadow coming loose from the feet.
3. **Talking:** Kling Avatar v2 Standard, about C$0.08 a second, which The Annex's newest scenes use for almost everything. For a grave line it keeps smiling on, use OmniHuman 1.5 (C$0.23 a second), but not on a rich picture that hides a face: it revealed the whole face in our test. Clean fake lettering with `untext.py`.
4. **Finish, in this order** (`../StudioKit/tools/episode_render.py`; the settings used are in `experiments/model-benchmark/three/edit/spec_common.py`): clips slowed to 0.8 speed (The Annex goes from 0.33 to 0.8), a push from 1.00 to 1.03, the grade (`day` indoors, `night` outdoors, `dread` for fear), `drizzle` or `shower` outdoors, film grain, captions in IBM Plex Sans.
   - **The `night` grade is dark on a phone,** and Fox's black coat can disappear in it. A lighter one is suggested but not made yet.

**When The Lens uses this look, The Lens's rules win:** no faces, no music, present day, nothing from The Annex's story, characters or places.
**Not tested yet:** Fox speaking, his inner-voice look, and two people handling something.

## True for every look

- **Voices (creator, 25 Dec 2026): Fox stays on ElevenLabs v3,** voice Chris, stability 0.5, exactly as in Episodes 1 to 6. **Every other character uses ElevenLabs v4,** stability 0.5 (Tariq is Bill). v4 comes out 5 to 11 dB quieter than v3, so match the loudness in the mix. Fox moves to v4 only when it can carry his exact v3 sound. Write Arabic words in Arabic letters inside the line.
- **Word check:** Scribe v2 (`fal-ai/elevenlabs/speech-to-text/scribe-v2`), one take at a time.
- **Sounds:** Sound Effects v2 (or v3, same price; pick by ear). No music.
- **Heads:** a person seen from behind often comes out half side-on, with a nose showing. Fix it with one paid edit: "Change only the head: he now looks straight away from us, only the back of his head shows. Keep everything else exactly the same."
- **Motion:** ask for one small action. Lifting a mug to the mouth turned the head and showed a nose in every model. Keep the head still, or give the clip the same first and last picture (`end=`). Zoom in on the head across the whole clip before using it.
- **No 3D sketch as the first reference** with Nano Banana Pro: it copied or ignored it.
