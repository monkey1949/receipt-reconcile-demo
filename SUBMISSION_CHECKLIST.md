# Merry Shipmas 2026 — Submission Checklist

Event: **Merry Shipmas**, by NERDCONF. Online edition: Dec 12 10:00 PT to Dec 19 23:59 PT, 2026
(= Dec 13 02:00 to Dec 20 15:59 Beijing time). Free registration on Luma, already open:
https://luma.com/26pn0mh3
Prizes (official Luma page, checked Dec 11, 2026 — re-check before submitting):
- **No guaranteed $100 OpenAI credit per participant.** The official page only says partner
  perks and starter credits unlock inside app.merryshipmas.com after picking a challenge;
  third-party listings describe the OpenAI credits as a limited pool, amount not stated.
- Nebius challenge: 1st $1,000, 2nd $500 in credits. Other challenges (Fetch.ai, Linq,
  Shelled AI, People's Choice, Community Cup, Open build, Judge's prize) bring the total
  prize pool to over $10,000 — pick a challenge ReceiptCheck honestly fits.
- app.merryshipmas.com says "Everything opens Saturday, Dec 12" (checked Dec 11), so
  onboarding / challenge picking cannot be finished before the app opens.

## What Devpost asks for (prepare all of these)

- [ ] **Project title:** ReceiptCheck
- [ ] **Tagline (one line):** Catch the wrong total before it hits your books.
- [ ] **Project description:** paste `PITCH.md` (the pitch section, under 200 words)
- [ ] **Public GitHub repo link:** create a public repo from this folder (`receipt_check.py`, `README.md`, `sample_data/`, `demo/`)
  - [ ] Repo is public (Devpost judges can't open a private repo)
  - [ ] `README.md` is the repo front page — check it renders correctly
  - [ ] No API keys, passwords, or personal data in the repo (there are none — verify with a search before pushing)
- [ ] **Demo video (2–3 min):** YouTube link, set to **Unlisted** (not Private). Follow `PITCH.md` outline.
  - [ ] Video shows the web demo catching R003 (−1.60) and R005 (+0.05)
  - [ ] Video shows the terminal run and the red-highlighted Excel export
  - [ ] Subtitles on (YouTube auto-captions, numbers fixed by hand)
- [ ] **Cover image / screenshots (at least 1):** screenshot of `demo/index.html` with the two red rows visible; screenshot of the Excel mismatch sheet
- [ ] **"What inspired you / What I learned / What's next"** (Devpost fields — 2–3 sentences each):
  - Inspired: small sellers type receipts by hand; OCR tools read totals but never verify them
  - Learned: money must be compared in integer cents, not floats; a 0.01 tolerance catches real errors without false alarms
  - What's next: OCR from receipt photos, batch folders, per-cell change log
- [ ] **Tags:** python, receipts, excel, csv, small-business, fintech, offline
- [ ] **Team:** solo (or add teammates before submitting if any join)
- [ ] **"Built with" / tools used:** Python 3, openpyxl, vanilla JS, Claude Code CLI

## Daily plan (Beijing dates; event runs Dec 13 02:00 – Dec 20 15:59 Beijing)

| Day | Do this |
|---|---|
| **Fri Dec 11 (today)** | Register on Luma now (registration is already open; do not wait). Create the public GitHub repo from this folder and confirm it opens while logged out. |
| **Sat Dec 12** | App is not open yet (opens Dec 12 PT = Dec 13 early Beijing). Polish `demo/index.html`, take the 2 screenshots for Devpost. |
| **Sun Dec 13** | Once app.merryshipmas.com opens, finish onboarding and pick a challenge ReceiptCheck honestly fits, to unlock any starter credits (limited pool, first-come unknown). Test with **5 real receipts** if available. |
| **Mon Dec 14** | Fix any bug real numbers expose; draft the Devpost page text. |
| **Tue Dec 15** | Record the demo video (follow `PITCH.md`). One clean take, then cut mistakes. Upload to YouTube as Unlisted. |
| **Wed Dec 16** | Finish the Devpost draft: title, tagline, description, screenshots, video link, "inspired / learned / next". |
| **Thu Dec 17** | Submit on Devpost. Then open the submission while logged out and click every link — repo, video, demo — to confirm they all work. |
| **Fri Dec 18 – Sat Dec 19** | Buffer days: fix anything broken, re-record any unclear video part, confirm the submission shows as received. |
| **Sun Dec 20, before 15:59 Beijing** | Final check that the submission is live (deadline Dec 19 23:59 PT). Claim any starter credits per the in-app instructions — amount and availability are not guaranteed. |

## Rules to double-check on the official event page before submitting

- [ ] Is the project required to be built **during** Dec 12–19, or can it build on earlier work? (ReceiptCheck's core script was written Dec 9 — if the rules require a fresh build, frame the entry as the demo page + packaging built during the event, and say so honestly in the description.)
- [ ] Exact submission deadline time and timezone (official page: Dec 19, 23:59 PT = Dec 20, 15:59 Beijing — re-confirm in the app)
- [ ] How starter credits are claimed inside the app, and whether any limited-pool OpenAI credits remain (no $100-per-participant guarantee on the official page)
- [ ] Whether the demo must be deployed live somewhere, or a local HTML file + video is enough
- [ ] Team size limits and whether solo entry is allowed
