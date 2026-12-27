# The four looks

**New here?** `LOOKS AND COSTS.md`: every look, price and test result. `../DECISIONS.md` and `../STATUS.md`: what was decided and what is still open. `annex/FUTURE PLAN.md`: the parked goal.

Saved 25 December 2026 so nothing is lost. The creator calls them by these names:

| Say | What it is | Cost an episode* |
|---|---|---|
| **Ink look** | The look until 25 Dec 2026: how the Episode 2 remake was made. Strong black shadows, simple rooms | about C$11.25 |
| **Upgraded look** (saved as Rich Ink) | **In use.** Every place full of real, worn things | about C$10.76 |
| **Cheaper Annex** | The Annex's pictures and finish, with cheaper, steadier motion | about C$13.47 |
| **Annex, top tier** | Top tier. Made the way The Annex itself is produced | about C$16.89 |

\* 17 shots, 82.8 s, voices on ElevenLabs v4 (Fox stays on v3, which adds a few cents), 1 US$ = C$1.42, with 1 extra picture and motion clip in 4 and 1 extra talking clip in 2. **Episodes 1 to 5 really averaged 2.3 times the cost of the clips they used**, so a hard episode costs more.

**The look in use is written in `IN USE.txt`.** Only the creator changes it. **In use since 25 Dec 2026: the Upgraded look. Always talk to him in his words: Ink look, upgraded look, cheaper Annex, Annex top tier.** "Current look" means whichever one is in use. Model names are small print.

## If you are an agent and the creator says "switch to ..."

1. Run `python3 looks/look.py switch "cheaper annex"` (or ink, "rich ink", annex).
2. Read that look's `RECIPE.md` and look at its `samples/`.
3. Build every request with `look.py` (see the top of the file). It fills in the models, settings and fixed words. You write only the scene, the things in the room and the action.
4. Add a line to the decisions log of the project that uses the look, and to `../DECISIONS.md`.
5. Price the episode and get his approval before paying, as always.

A look never changes these: no visible faces, Fox's design, his inner-voice look and sound (kept in The Lens's own project), no music, no kids or women's faces, and a Qur'an verse is never drawn by a model. **Never mix two looks inside one episode.**

**Voices, in every look: Fox is ElevenLabs V3, everyone else is V4** (`voices/README.md`).

## To see everything

Open `LOOKS.html` (the four looks side by side, with sound and costs) and `../experiments/model-benchmark/BENCHMARK.html` (the model tests). Rebuild both with `python3 looks/make_pages.py`; it is free.

## The night city styles and the downloads

- **`night-city/`**: Painted Animation (the creator's pick for that story), Dark Deco and Rotoscope, each at four quality levels. They are for that story only; The Lens stays on the looks above. Exact words: `night-city/words.py`. Page: `night-city/index.html`, built by `night-city/page.py`.
- **`packs/`**: one download per look, for anyone, and one zip for each quality level of the three night city styles. Each has `START HERE.md`, `settings.json`, the real requests, inputs, samples, `make.py` and `finish.py`. Rebuild with `python3 looks/build_packs.py [NAME]` after any change to a look; never edit a pack by hand.
- **`storybook/`**: the narrated storybook look at four prices. Exact words: `storybook/words.py`. Page and downloads: `storybook/build.py`. Homepage walks: `site/story_loops.py`.
- **To add a new look to the website:** add it to `build_packs.py` (and `night-city/words.py` if it belongs there), build the pack, then the pages, then `site/build.py`. Steps to publish: `../HOW WE WORK.md`.

## When better or cheaper models come out

A look's name is its style, not its models, so Ink stays Ink whatever makes it. Follow `RUN THE BENCHMARK AGAIN.md`, then record any approved change in `HISTORY.md`.

## What is in each folder

- `RECIPE.md`: the method in plain words, with what went wrong and how to avoid it
- `samples/`: the same three moments in every look, as stills and one video
- `real calls/`: the exact requests that made the samples

`looks.json` holds the fixed words and settings (edit `build_json.py`, then run it). `python3 looks/look.py check` proves the recipes still match the real calls. It is free. The full study is in `experiments/model-benchmark/REPORT.md`.
