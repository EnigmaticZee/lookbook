# Run the benchmark again

For when the creator asks "what is better out there now?" Round 1 (25 Dec 2026, `experiments/model-benchmark/`) is the baseline. Never overwrite it: make `experiments/model-benchmark-<date>/`.

1. **Research, free.** Look at fal.ai's current pictures, video, talking and voice models. Read each price from its own fal.ai page that day; old prices are in round 1's `bench.py`. List only models that could beat today's on quality or cost.
2. **Price it** and get the creator's approval before any paid call (rule 11). Round 1's "no cap" was for round 1 only.
3. **Use the same test shots** so results compare: `setA/` in round 1 holds the pictures, motion, talking and voice tests, each with the exact request beside it. Also remake the three moments in `looks/<look>/samples/` (walking, kitchen, speaking).
4. **Test fairly.** Same wording and references for every model. Always run the model in use today again beside the new ones. At least 3 tries for any model that might win; round 1 had too few for some.
5. **Judge blind.** Shuffle and hide the names. Look at many frames of each clip, zoomed in on faces, hands and lettering. Ask the creator to judge flicker, lip match and sound.
6. **Known traps from round 1:** no 3D sketch as the first reference for Nano Banana Pro (it made a good model look bad); lifting a mug shows the nose; Kling Avatar burns in fake captions; one word check at a time.
7. **Show him** a page like `BENCHMARK.html`, with what is used today marked and anything below today's quality left out (but kept on disk).
8. **Judge by cost per usable clip,** redos included. He turned down a new picture model that saved about C$3 an episode because quality might slip.
9. **Only if he approves:** change `build_json.py`, run it, run `look.py check`, remake the samples, and add a row to `HISTORY.md`.

## Fox's voice, 25 Dec 2026

He loves how V3 sounds and wants V4's breath and feeling. What did not give V4 the V3 sound: similarity at 1.0, the ElevenLabs voice changer. Asking V4 for a deep chest voice lowered it, but he still preferred V3. **What to try first: V3 with breaths and shifts written inside the line,** such as `[exhales slowly]`, `[soft inhale]`, `[quiet, breathy]` and `...` (recipes in `experiments/model-benchmark/fox_breath.py`). It kept V3's depth. Eight of the nine takes checked had every word right; one was heard as "let them look", so check each take. **He rejected it:** the breaths sat where nobody would breathe. What he likes in V4 is the way the line is said, not the breath.

**Decided: Fox stays on V3, every other character uses V4,** until V4 can carry his exact V3 sound. Kept only as a reference (`voices/README.md`): V4's performance with V3's sound through `resemble-ai/chatterboxhd/speech-to-speech` (US$0.02 a minute; source = the V4 take, target = `refs/fox_v3_sound.wav`; `fox_last.py`). It measured close to V3, but blurred "Allah" into "a lot" in 3 of the 8 takes that say it, so word-check every take. Lines run longer: 3 s became 6 to 7 s.
