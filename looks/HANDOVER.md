# Handover: the looks and the benchmark

Everything from the benchmark chat (25 Dec 2026) that a new chat needs. Read `README.md` for the looks themselves.

## Decided by the creator, 25 Dec 2026
1. **Look:** the Upgraded look (saved as Rich Ink) is in use for every new Lens episode and Fox video. He compared it with a dark version and chose the regular one. The look before it is the Ink look.
2. **Voices:** Fox stays on ElevenLabs V3 (Chris, stability 0.5, no breath tags). Every other character uses V4. The V3+V4 mix is only a reference (`voices/README.md`).
3. **Talking shots:** HeyGen Avatar 6 Turbo, with Kling Avatar as the backup if a shot fails twice.
4. **Pictures and motion do not change:** Nano Banana Pro and Seedance 1.5 Pro 720p. A small saving is not worth any quality risk.
5. **Details he wants:** rain visible in the windows when it rains, and a big table that fills the shot in table scenes.

These were sent to four chats: TheLens project review, Redo Episode 1, Fox character video ideas, Series pitch with Fox.

6. **Future goal, parked:** the top-tier Annex look, when there is more money. Full plan: `annex/FUTURE PLAN.md`.

The main documents (`CLAUDE.md`, `CONTEXT.md`, bible, voice cards, StudioKit playbook) were updated to match on 25 Dec 2026.

## Not done yet
- Fox himself has not been tried in the Upgraded look, speaking or in his inner voice. Episode 3 makes those shots first.
- Lip match, flicker and sound were not judged by an agent in playing video. They need his eye.
- Episode 3's price needs his OK, in the Redo Episode 1 chat.

## How to talk to him about looks
Use his names: Ink look, Upgraded look, Cheaper Annex, Annex (top tier). Model names are small print, but voices must always show V3 or V4. "In use now" goes only on the look in use. Say plainly when a sample on the page has not changed yet.

## Lessons from this round
- "A dark window" paints solid black glass. Write "night rain falling outside the window".
- A darker or richer look is free: it is only wording.
- The same first and last picture keeps a head still in a clip.
- Editing a finished picture keeps the composition almost identical, which makes fair comparisons.
- For a darker talking shot, say the walls are no longer lit. "Much darker" alone barely changed it.
- One word check at a time: several at once gave wrong results.

## Cost
Tests cost US$40.03 in all (about C$57): US$36.74 for round 1, then US$3.29 for the kitchen, voice and dark-version tests. An Upgraded episode is estimated at C$10.76 (17 shots, 83 s, normal redos, HeyGen included). Episodes 1 to 5 really averaged 2.3 times the cost of the clips they used.

## Open the pages
`LOOKS.html` and `../experiments/model-benchmark/BENCHMARK.html` open with a double click: every picture, clip and sound is inside the file. Rebuild them with `python3 looks/make_pages.py looks` or `benchmark`.

## Online: Lookbook, one public repository (creator's choice, 25 Dec 2026)
https://enigmaticzee.github.io/lookbook/ : homepage, looks and benchmark. He asked that it not be called The Lens. Repository: https://github.com/EnigmaticZee/lookbook, **public, so never put a key, email or anything private in it.**

- **`main`:** a copy of `looks/` and `experiments/model-benchmark/`, raw tests included. He approved that: the shadowed faces are fictional. Left out: `review/` (scratch) and `research/pages/` (other sites' pages). The README is `site/readme/README.md`.
- **`gh-pages`:** the website. Rebuild with `python3 looks/make_pages.py looks benchmark`, then `python3 looks/site/build.py <clone of gh-pages>`. If a price or look changes, change `site/index.html` and the README too.
- **No Claude co-author line in its commits (creator).** Only open-license fonts: the brand font is paid and must not be uploaded.
- It does not update by itself.
