# Lookbook: start here

**Lookbook** compares ways to make painted noir animation with AI tools: what each look is, how to make it, and what it costs. It is pictures, clips, prices and tests, **not a coding project**. The scripts only build the pages and the downloads.

Website: https://enigmaticzee.github.io/lookbook/ · Repository: https://github.com/EnigmaticZee/lookbook

> **Only here for a look or a price?** Read `looks/LOOKS AND COSTS.md`, then go back to your own project and its rules. The rest of this file is for work on Lookbook itself.

## First, every session
1. Read `STATUS.md`, `DECISIONS.md` and `HOW WE WORK.md`, then the newest file in `history/`.
2. Run `git fetch` and `git status`. If GitHub has something newer, say so before changing anything. Never discard local work.
3. If he asks about the past ("did we test…", "why did we…"), search first: `grep -rin "words" *.md history looks/*.md experiments/model-benchmark/REPORT.md`. Say which file it came from. If it isn't recorded, say so. Never guess.

## Rules
1. **Stay in this folder.** Read elsewhere if you must, but change nothing outside it. Copy something in only if it is truly needed.
2. **Everything here is public.** No keys, emails, real names, computer paths, chat links, or plans that haven't been announced. Notes are summaries, not chat transcripts. Run `python3 check.py` before every push.
3. **Ask before spending.** New paid tests need his yes on a price in Canadian dollars. Building pages and downloads is free.
4. **He decides the looks.** Never change what is in use, and don't push the Annex look: it is parked.
5. **The look rules never change:** no visible faces in The Lens, no women's faces, no children, no Prophets or Companions, no real people or brands, and AI never makes Qur'anic or Arabic text.
6. **One public repository.** Don't create another one, and don't make a private one for notes.
7. **Commits are his alone:** no AI co-author or "generated with" lines. Only open-license fonts.
8. **Ask him before removing anything,** even one line of text, and tell him what was removed. The monthly limit in `REPORT.md` stays: he wants it shown.
9. **Never delete `looks/packs/`.** The night city requests and inputs exist only there.

## While you work and before you finish
- A decision: add it to `DECISIONS.md` the same day, with the reason. If the reason isn't known, write "reason not recorded".
- Every session: update `STATUS.md`, and add what he asked and the answer to `history/YYYY-MM-DD.md`, in summary.
- Push when he says so. Pushing `main` updates the notes and files. The website changes only when `gh-pages` is pushed (`HOW WE WORK.md`).

## Where things are
| Place | What |
| --- | --- |
| `looks/LOOKS AND COSTS.md` | Every look, price and tool on one page |
| `looks/ink`, `rich-ink`, `cheaper-annex`, `annex` | One folder a look: recipe, samples, the real requests |
| `looks/night-city/` | The night city comparison |
| `looks/packs/` | One download per look. The zips are only on the website branch |
| `looks/site/` | The homepage and the script that builds the website |
| `experiments/model-benchmark/` | The study: `REPORT.md`, `RESULTS.csv`, `ledger.csv`, every test |

Some recipes name files in `StudioKit`, `TheAnnex` or The Lens's own project. Those are the creator's other, private projects and aren't here.

## On a new computer
Clone the repository and open it (about 2.5 GB). Ask him for his list of private words and save it as `.private-words`, so `check.py` can look for names and unannounced plans too. Most agents read `AGENTS.md` by themselves. If yours looks for another name, make a local link to this file; `.gitignore` keeps it out of the repository. Paid tests also need `FAL_KEY` in an `.env` file in a folder above, and the creator's own `StudioKit` beside that folder. Nothing free needs either.
