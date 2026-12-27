# Model benchmark: how low can an episode of The Lens cost?

25 December 2026. Prices in Canadian dollars at 1.42 (fal.ai bills in US dollars). **Decided after this study (creator, 25 Dec 2026):** the Upgraded look, HeyGen for talking shots with Kling Avatar as the backup, ElevenLabs V4 for everyone except Fox, who stays on V3. Nano Banana Pro and Seedance 1.5 Pro 720p stay. Short version: `../../looks/LOOKS AND COSTS.md`. **Its prices are the final ones; the ones below are from during the study and differ slightly.** Total spent, follow-ups included: US$40.03. Where the text below says "today" or "current look", it means the Ink look.

## Latest: the creator's decision and the three-way test (25 Dec 2026, evening)

- **The current look keeps today's models.** The saving (about C$3.25 an episode) is not worth even a small drop in quality (creator). ElevenLabs v4 for voices stands.
- **New test: our current version, a cheaper Annex, The Annex.** Three moments, each made the whole way through. Both Annex versions share the same stills, painted The Annex's own way: its locked style words (year changed to present day), text only, Nano Banana Pro at 2K, its motion wording, and its grade, rain and grain in the edit.

| Per episode, 17 shots, redos included | Our current version | Cheaper Annex | The Annex |
|---|---|---|---|
| Pictures | Nano Banana Pro, C$4.53 | Nano Banana Pro, C$4.53 | Nano Banana Pro, C$4.53 |
| Motion | Seedance 1.5 Pro 720p, C$2.71 | Seedance 1.5 Pro 1080p, C$5.42 | Kling v3 Standard, C$8.35 |
| Talking | Kling Avatar, C$3.58 | HeyGen, C$3.09 | Kling Avatar, C$3.58 |
| **Whole episode** | **C$11.50** | **C$13.55** | **C$17.15** |
| 8 episodes a month on fal.ai | US$65 | US$76 | US$97 |

- **Correction:** The Annex was priced with OmniHuman for talking (C$22.85). Its newest scenes use Kling Avatar for almost everything, so C$17.15 is the fair figure.
- **Correction:** Nano Banana Pro did badly in the first picture round because of the 3D sketch method. Without the sketch it painted the right scene in the right style here; only turned heads and a lit nose edge needed fixing.
- **What was seen:** Kling let the walking man shrink quickly and his shadow come loose from his feet; Seedance kept both steady. HeyGen and Kling Avatar both kept the face black. One take each (more for the kitchen shot), judged by an AI agent, not blind.
- **Face rule:** lifting a mug made the head turn and show a nose in all three. Keep the head still, or give the clip the same first and last frame.
- Files: `FOR REVIEW/6...`, code `three_way.py`, `annex_way.py`, `annex_move.py`, `mug2.py`, `mug3.py`, `three_final.py`.

**Upgraded current look (possible, and the cheapest of all): about C$10.85 an episode, US$61 a month for 8.** Our own style words plus a list of real, worn things in the room and muted colors, still on Nano Banana Pro; Seedance 1.5 Pro 720p; HeyGen for talking (C$4.53 + C$2.71 + C$3.09 + sound C$0.53). With Kling Avatar instead of HeyGen it is about C$11.35. Three shots, one take each, no face showing. Files: `FOR REVIEW/7...`, code `upgraded.py`, `upgraded_final.py`.

*The sections below are the earlier study. Where they recommend GPT Image or a C$22.85 Annex price, the notes above replace them.*

## The answer (earlier study)

**Yes, we can save about 30%, and quality holds.** Most of it comes from one change: the picture model.

| Episode 3's locked plan: 17 shots, 82.8 s | Today | My pick | Load on fal.ai per episode |
|---|---|---|---|
| **Set A, current look** | C$11.50 | **C$8.25** | about US$6 |
| **Set B, richer look, 1080p motion** | C$22.85 (The Annex way) | **C$10.95** | about US$8 |

These are worked out from the prices tested here and the shot plan, not from a finished episode. Redos are included: 1 extra picture and motion clip in 4, 1 extra talking clip in 2, the same for every option. "Today" is how the Episode 2 remake was made. The older 25-shot plan would cost C$13.95 today and C$9.80 with my pick (Set B: C$25.35 and C$13.50).

**Per month, at two episodes a week (8):** Set A about C$66 (US$46), Set B about C$88 (US$62). The US$250 ceiling would cover about 43 episodes of Set A or 32 of Set B, but carousels and The Annex share it.

## Set A: current look

| Job | Used today | My pick | Why | How sure |
|---|---|---|---|---|
| Pictures | Nano Banana Pro, C$0.21 (THE ANNEX too) | **GPT Image 2.6 Flare, C$0.09** | 15 of 18 passed blind, average 8.1 of 10. Nano Banana Pro: 0 of 12, average 4.4 | Good |
| Motion | Seedance 1.5 Pro 720p, C$0.18 for 5 s | **Keep it** | Cheapest model that did the walk and the handover cleanly, 2 takes each | Good |
| Talking | Kling Avatar v2 Standard, C$0.08 a second | **HeyGen Avatar 6 Turbo, C$0.071 a second** | 5 of 6 passed. Kling burned fake captions into all 4 | Fair: saves little money, but saves repairs |
| Voices | ElevenLabs v3 | **ElevenLabs v4, same voices: APPROVED by the creator, 25 Dec 2026** | The creator listened and found the acting better. 20% cheaper, only cents an episode. Arrives 5 to 11 dB quieter, and Fox's short lines run about 1 s longer | Good |
| Word check | ElevenLabs speech-to-text | **Scribe v2** | About C$0.18 less per episode; read 6 of 6 single takes correctly | Good |
| Sound effects | Sound Effects v2 | **Choose per sound, v2 or v3** | Same price. Levels in v3 were uneven: rain 14 dB quieter than v2, cloth 22 dB louder | 3 sounds, 1 take each, not judged by ear |

## Set B: richer look

| Job | The Annex uses | My pick | Why | How sure |
|---|---|---|---|---|
| Pictures | Nano Banana Pro, C$0.21 | **GPT Image 2.6 Flare, C$0.09** | 2 of 3 passed; Nano Banana Pro 0 of 3 | Fair, 3 pictures each |
| Motion | Kling v3 Standard, C$0.60 for 5 s | **Seedance 1.5 Pro 1080p, C$0.37 for 5 s** | Keeps nearly twice the fine detail of 720p. 720p (C$0.18) passes too and brings Set B down to Set A's price | Fair, 2 clips each |
| Talking | OmniHuman 1.5, C$0.23 a second | **HeyGen Avatar 6 Turbo** | The one clip passed at 8 of 10 | Weak, 1 clip each |

## Pictures and motion side by side

Pictures and motion are two separate paid steps: one model paints the still, another moves it. Costs are for 17 pictures and the 11 motion clips in Episode 3's plan, redos included. The 6 talking clips are extra.

| Choice | Picture model | 17 pictures | Motion model | 11 clips |
|---|---|---|---|---|
| Used today | Nano Banana Pro | C$4.53 | Seedance 1.5 Pro 720p | C$2.71 |
| My pick, Set A | GPT Image 2.6 Flare | C$1.91 | Seedance 1.5 Pro 720p | C$2.71 |
| My pick, Set B | GPT Image 2.6 Flare | C$1.91 | Seedance 1.5 Pro 1080p | C$5.42 |
| Cheapest that can match today | Muse Image 2 | about C$0.50, painting each twice | Seedance 1.5 Pro 720p | C$2.71 |
| The Annex | Nano Banana Pro | C$4.53 | Kling v3 Standard | C$8.35 |

Muse Image 2 passed 4 of 7 (Set B: 1 of 2), with bad hands and a stray arm in the failures. Seedance 1 Pro Fast would cost C$2.26 for motion, but the coat changed in both walking clips, so it is below today.

## What no model solved

- **Fox taking the book down:** in every clip he turned side-on after about 3 seconds and his profile showed. New wording did not fix it (4 of 4). Cut before the turn, at about 2.6 s, or keep the takedown off screen.
- **The unwrapping:** no model untied the string believably. Episode 3 no longer needs it: the cover is now a sewn green sleeve with a flap (25 Dec 2026). These clips still count as evidence of how each model handles hands. The new action, lifting the flap and sliding the Qur'an out, has not been tested.

## How the test was done

- The same shots, references and wording for every model: six pictures, five motion shots, two talking lines, six voice lines, three sounds. Failed clips were kept, not hidden.
- Reviewers who did not know the models scored shuffled, unnamed results. First round: two reviewers each. Second round: one.
- The spend was **about US$25 (C$35)**, read from fal.ai's own billing record. The log shows slightly more because GPT Image was logged high.

## What is still uncertain

- The pictures used our new method: a 3D sketch as the first reference. Nano Banana Pro often ignored that sketch or copied the kitchen reference. It did better in the Episode 2 remake, where only 2 of 12 pictures were repainted, so its score here is harsh.
- GPT Image pictures are a little darker and moodier than today's. Don't mix the two inside one episode.
- Reviewers saw frames, not playing video. Flicker, and how well lips match the voice, need the creator's eye. A free measurement found HeyGen's mouth follows the sound about as well as Kling's or better.
- HeyGen gave Fox one badly drawn hand in three short takes, and keeps his mouth subtle.
- The creator has judged the voices by ear and prefers v4. Sound effects have not been judged by ear.
- Speech-to-text for free on this Mac was not tested: it needs a macOS permission.

## Recommendation

Replaced by the creator's decisions at the top of this file.

## Files

- `FOR REVIEW/`: today, my pick, cheapest and The Annex side by side (`four_way.py` builds them), and other labeled comparisons and the listening page
- `RESULTS.csv`: every picture, clip and voice, rejects included, as the baseline for repeat tests
- `blind_reviews.csv`: every blind score. `cost.py`: the episode sums. `research/`: prices with page and date
