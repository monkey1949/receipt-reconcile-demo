# Merry Shipmas 2026 — ReceiptCheck

## Project pitch (under 200 words — 148 words)

**ReceiptCheck catches the wrong total before it hits your books.**

Small shops and freelancers still type paper receipts into a spreadsheet by hand — or run them through an OCR app. Either way, nobody checks the math. If the printed total is wrong, the wrong number goes straight into the books, and nobody notices until tax time.

ReceiptCheck adds the missing step: it verifies that `subtotal + tax = total` on every receipt. Give it a list of receipts, and it flags every total that doesn't add up, shows the exact difference, and exports a workbook with the bad rows highlighted in red.

It is fully offline — no account, no login, no data leaves your computer — and the same check runs two ways: a Python command-line tool and a one-page web demo that works in any browser.

In testing, 5 sample receipts came back with 2 mismatches: one restaurant total short by 1.60, one hardware total over by 0.05. Small errors, real money, caught in seconds.

Next step: read the numbers straight from a receipt photo with OCR, so nothing has to be typed at all.

## 2-minute demo video outline

Total: ~2:00. Record a clean screen capture (1080p) with voiceover. No face cam needed.

| Time | Shot (what's on screen) | Voiceover points |
|---|---|---|
| 0:00–0:15 | Hook: a paper receipt on a desk, then the same numbers typed into a spreadsheet | "Every small business types receipts into a spreadsheet. Nobody checks the math. One wrong total, and your books are wrong until tax time." |
| 0:15–0:35 | Problem close-up: highlight the printed total on a receipt; show a wrong total slipping into a totals column unnoticed | "OCR apps read the receipt — but they don't verify it. A mis-keyed digit or a tax slip passes straight through." |
| 0:35–0:50 | Open `demo/index.html`, click **Load sample** | "ReceiptCheck adds the missing step. It checks one thing: subtotal plus tax equals total." |
| 0:50–1:20 | Click **Check receipts**. R003 and R005 turn red; summary chips show 5 checked, 3 match, 2 mismatch | "Five receipts in, two come back red. The restaurant total is short by 1.60. The hardware store is over by 5 cents. Small errors — real money." |
| 1:20–1:40 | Click **Download results (CSV)**; then terminal: `python3 receipt_check.py sample_data/sample_receipts.csv`, show the same 2 mismatches and the red-highlighted Excel file | "Same check from the command line, exported to Excel with the bad rows in red. Fully offline — your numbers never leave your computer." |
| 1:40–2:00 | Closing card: project name, GitHub link, "What's next: OCR" | "ReceiptCheck — catch the wrong total before it hits your books. Next: read the numbers straight from a receipt photo, so nothing has to be typed at all." |

### Recording checklist

- [ ] Quiet room; phone mic is fine, or laptop mic — test 10 seconds first
- [ ] Screen capture at 1080p, browser zoom 100%, hide bookmarks bar and notifications
- [ ] Record the demo in one take if possible; cut mistakes, don't re-record the whole thing
- [ ] Export as MP4, upload to YouTube as **Unlisted**, paste the link into Devpost
- [ ] Add English subtitles (YouTube auto-captions, then fix the numbers) — judges watch on mute more than you think
