# Voices (creator, 25 Dec 2026)

**Fox: ElevenLabs V3. Everyone else: ElevenLabs V4.** The same in all four looks. `look.py` picks the right one by itself: voice `Chris` (Fox) goes to V3, any other voice to V4.

## Kept as a reference: Fox, V3 + V4 combined

Not in use. Use it only if the creator asks to switch Fox. It says the line the way V4 does, with Fox's V3 sound.

1. Record the line in V4 with voice Chris, stability 0.5.
2. Send it to `resemble-ai/chatterboxhd/speech-to-speech` with `source_audio_url` = the V4 take, `target_voice_audio_url` = `target - Fox V3 sound.wav`, `high_quality_audio` = true. US$0.02 a minute.
3. **Check the words of every take.** "Allah" came out as "a lot" in 3 of 8 test takes. Redo any that slip.

Samples are in the folder beside this file. The code is `experiments/model-benchmark/fox_last.py`.
