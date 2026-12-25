# Test plan and price (25 Dec 2026). Approved by the creator the same day, with no cap

**No spending cap (creator, 25 Dec 2026: "Dont set any cap please").** The first draft had one of US$20, which he had not chosen. Every call is still logged in `ledger.csv`.
Shots come from Episode 3's sketch: Fox **reaching**, **unwrapping** and **passing** the Qur'an, Tariq talking, Fox talking, the street walk.
Same layout frame, same references, same prompt for every model. Blind reviewers score afterward.

| Step | What | US$ (highest expected) |
|---|---|---|
| A1 | 11 picture models on the hardest picture (reach), one each | 0.75 |
| A2 | Best 5 or so on three more pictures, plus a second try each on reach | 1.80 |
| A3 | Hard motion: 7 models on reach, best 4 on unwrap, pass, street | 3.60 |
| A4 | Quiet motion: 7 cheap options on one shot | 0.80 |
| A5 | Talking: 5 options, two lines (Fox, Tariq) | 1.60 |
| A6 | Voices: v3, v4, v4 Turbo on 6 lines; word check | 0.15 |
| B1 | Richer pictures: best 4 models, 2 pictures | 0.80 |
| B2 | Richer motion at 1080p: 5 models, 2 shots | 3.00 |
| B3 | Richer talking: 4 models, 1 line | 1.40 |
| | **Planned** | **13.90** |
| | Left for second tries | 6.10 |

Not re-tested, because the playbook settles it: OmniHuman 1.5 against Kling Avatar Standard for faces in shadow; Kontext for hidden faces; Kling Avatar Pro.

## Where it stands

**Finished 25 Dec 2026.** About US$25 really billed. Read `REPORT.md`; every result, rejects included, is in `RESULTS.csv`.

## Price-list arithmetic only, NOT a result (25-shot plan, no redos, US$)
| | Now | Cheapest candidates, if they pass |
|---|---|---|
| 25 pictures | 3.75 (Nano Banana Pro, 0.15) | 1.75 (about 0.07) |
| 6 talking shots, 22 s | 1.24 (Kling Avatar, 0.0562/s) | 0.88 (H3 Max Turbo 768p, 0.04/s) |
| 14 quiet clips | 1.45 (Seedance 1.5 Pro, 4 s minimum) | 1.00 (Seedance 1 Pro Fast, 2 s minimum) |
| 5 hard clips, 5 s | 2.10 (Kling v3 Standard, 0.084/s) | 1.00 (about 0.04/s) |
| Voices, word check, sounds | 0.60 | 0.20 |
| Total | 9.14 | 4.83 |

Shot counts by type are my own reading of the sketch. Clip lengths are assumed. Whether quality holds is untested.
Facts from the price pages: Fox's voice Chris is also offered on ElevenLabs v4 (0.08 per 1,000 characters) and v4 Turbo (0.04), against v3 at 0.10. Speech-to-text costs 0.03 a minute, while our tool logs 0.05; Scribe v2 costs 0.008.
Free speech-to-text on this Mac: supported on-device, but macOS has not yet granted speech recognition permission. Not tested.
