# How we work

## With him
- He is a product designer who judges by looking. Show a page, picture or clip; don't describe it.
- Short, plain American English. Prices in Canadian dollars (US$1 = C$1.42 in these tests). One recommendation, with the reason.
- Use his names: Ink look, Upgraded look, Cheaper Annex, Annex. For voices, always say V3 or V4.
- In a comparison, mark what is in use now, and put versions side by side in one row. Leave out results that are clearly worse than today's, but keep them on disk.
- A small saving is never worth lower quality.
- Change only what he asked about. If something wasn't checked, say so.

## What the tests taught us
- A richer or darker look is free: it is only wording. Redos cost more than the choice of tool.
- "A dark window" paints solid black glass. Write "night rain falling outside the window".
- Give a clip the same first and last picture to keep a head still. Lifting a mug turns the head and shows a nose.
- For a darker talking shot, say the walls are no longer lit. "Much darker" barely changes it.
- To compare looks fairly, edit one finished picture: the composition stays almost the same.
- Taking a book off a shelf turns him side-on after about 3 seconds. Cut at 2.6.
- No 3D sketch as the first reference for Nano Banana Pro. It made a good tool look bad.
- One spoken-word check at a time.

## Run a new benchmark
Follow `looks/RUN THE BENCHMARK AGAIN.md`. Never overwrite an old round.

## Change the website
Run these from this folder. All of it is free. It needs `ffmpeg` and the Python packages Pillow, NumPy and OpenCV.

**First, on a new copy only:** the zips aren't on `main`. Copy `packs/*.zip` from the `gh-pages` clone (step 4) into `looks/packs/`, or the pages won't build.

1. Make the change in the right place (table below).
2. `python3 looks/build_json.py`, then `python3 looks/look.py check`. For any look whose words, settings or price changed: `python3 looks/build_packs.py NAME`.
3. `python3 looks/night-city/page.py`, `python3 looks/storybook/build.py`, then `python3 looks/make_pages.py looks benchmark`.
4. In a separate temporary folder: `git clone --single-branch -b gh-pages https://github.com/EnigmaticZee/lookbook.git site-copy`. Then, from here: `python3 looks/site/build.py PATH-TO/site-copy`.
5. Go through the checklist, commit in `site-copy`, and push it to `gh-pages`. GitHub takes a minute or two to show it.
6. Copy `looks/site/readme/README.md` over `README.md` if it changed. Then run `python3 check.py`, commit and push `main`.

**Where a price is written.** Change all that apply, then search for the old number.

| Price | Where |
| --- | --- |
| An episode in each look | The rates in `looks/make_pages.py` (the page adds them up), `cost_cad` in `looks/build_json.py`, and by hand in `looks/site/index.html` |
| A minute of night city | `looks/night-city/page.py`, `looks/build_packs.py`, `looks/site/index.html` |
| A Storybook film | `looks/storybook/words.py`; by hand in `looks/site/readme/README.md` and `looks/LOOKS AND COSTS.md` |
| A tool's own price | `PRICES` in `looks/build_packs.py`, and the rates in `looks/make_pages.py` |
| The written notes | `looks/LOOKS AND COSTS.md`, `looks/README.md`, the look's recipe, `looks/site/readme/README.md`, `STATUS.md`, and a new row in `looks/HISTORY.md` |

## Checklist before anything goes public
- [ ] `python3 check.py` is clean
- [ ] Prices match `looks/LOOKS AND COSTS.md` on every page
- [ ] Videos play, and Play and Stop work
- [ ] Copy prompt says "Copied" after a real click, and a download opens
- [ ] It looks right on a wide screen, a narrow window and a phone
- [ ] No faces, names or plans that shouldn't be there
- [ ] The commit has no AI co-author line
