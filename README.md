# ReceiptCheck — Catch the Wrong Total Before It Hits Your Books

**Merry Shipmas 2026 entry (NERDCONF, Dec 12–19, online). Built with an AI coding assistant (Claude Code CLI).**

## The problem

Small shops, freelancers and market sellers still type paper receipts into a spreadsheet by hand — or run them through an OCR app. Either way, **nobody checks the math**. If the printed total is wrong (a mis-keyed digit, a tax slip, a rounding error), the wrong number goes straight into the books, and nobody notices until tax time.

Existing receipt tools focus on *reading* the receipt. None of them verify that `subtotal + tax = total`.

## What this does

ReceiptCheck is a small, fully offline tool that adds the missing step: **a math check on every receipt**.

1. Give it a list of receipts (CSV): receipt number, merchant, date, subtotal, tax, total.
2. It computes `expected total = subtotal + tax` for each receipt.
3. If `|total − expected| > 0.01`, the receipt is flagged as a mismatch, with the exact difference and a plain-language reason.
4. It exports an Excel workbook (detail sheet + mismatch list) with mismatched rows highlighted in red — or a CSV with the same two sections.

No internet, no login, no account. Your numbers never leave your computer.

## Try it in your browser (no install)

Open `demo/index.html` in any browser. Paste a CSV, upload one, or click **Load sample** — it checks the receipts on the spot and highlights the mismatches in red. You can download the checked results as CSV.

## Try it from the command line

```bash
# Make the 5 sample receipts
python3 receipt_check.py --make-sample

# Check them (needs openpyxl for .xlsx output)
python3 receipt_check.py sample_data/sample_receipts.csv

# Or export as CSV instead (standard library only, no dependencies)
python3 receipt_check.py sample_data/sample_receipts.csv -o out.csv
```

Input CSV columns: `receipt_id, merchant, date, subtotal, tax, total`

## Sample result

5 sample receipts, 3 match, 2 don't:

| Receipt | Subtotal + Tax | Printed total | Result |
|---|---|---|---|
| R001 — Supermarket A | 100.00 + 8.00 = 108.00 | 108.00 | ✅ OK |
| R002 — Convenience store B | 59.50 + 4.76 = 64.26 | 64.26 | ✅ OK |
| R003 — Restaurant C | 120.00 + 9.60 = 129.60 | **128.00** | ❌ Off by **−1.60** |
| R004 — Bookstore D | 45.00 + 0.00 = 45.00 | 45.00 | ✅ OK (tax-free) |
| R005 — Hardware store E | 200.00 + 16.00 = 216.00 | **216.05** | ❌ Off by **+0.05** |

## Demo steps (for the video)

1. Open `demo/index.html`, click **Load sample** — 5 receipts appear.
2. Click **Check receipts** — R003 and R005 turn red, with the differences shown.
3. Click **Download results (CSV)** — the checked file is yours to keep.
4. Run the same check from the terminal: `python3 receipt_check.py sample_data/sample_receipts.csv` — same 2 mismatches, exported to Excel with the bad rows in red.

## What's next

- **OCR**: read subtotal/tax/total straight from a receipt photo or PDF, so nothing has to be typed by hand. The math check stays exactly the same.
- **Batch folders**: drop in a whole folder of receipts and get one workbook back.
- **Per-cell change log**: record what was corrected, so an accountant can see the audit trail.

## Honest limits

- This version checks numbers you have already entered (or that OCR produced). It does **not** read receipt images itself — OCR is the next step, not this one.
- The 5 sample receipts are fictional numbers for demo purposes. Real accuracy has to be tested on real receipts.
- The $15–$19 one-time price idea is a target, not a proven sale — no sales data yet.

## Tech

- Python 3, standard library only for the check and CSV output; `openpyxl` only for `.xlsx` export.
- The web demo is a single static HTML file with vanilla JavaScript — no server, no tracking, no data sent anywhere.
- Money is compared in integer cents to avoid floating-point errors; tolerance is 0.01.
