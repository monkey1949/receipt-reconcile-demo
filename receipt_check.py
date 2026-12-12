#!/usr/bin/env python3
"""receipt_check.py — 收据合计核对样品：小计 + 税 = 合计，对不上就标红。

What it does (能做什么):
  1. 读一份收据清单 CSV（商家、日期、小计、税、合计）。
  2. 逐张算：期望合计 = 小计 + 税；误差 = 收据合计 - 期望合计。
  3. 误差绝对值 > 0.01 就判定对不上，写清原因。
  4. 导出 .xlsx：明细（对不上的行整行标红）+ 对不上清单；
     也可以导出 .csv（明细 + 对不上清单两段）。

What it does NOT do: 不做 OCR、不联网、不登录。
  这是 MVP 样品：输入是已录入的数字（人工录入或 OCR 结果），
  核心是“数学核对”这一步。接 OCR（例如 PaddleOCR-VL）是下一步，
  不在这版里假装已实现。

Usage (用法):
  python3 receipt_check.py --make-sample
  python3 receipt_check.py sample_data/sample_receipts.csv
  python3 receipt_check.py sample_data/sample_receipts.csv -o sample_output/receipt_check.xlsx
  python3 receipt_check.py sample_data/sample_receipts.csv -o sample_output/receipt_check.csv

Sample CSV columns (示例列): receipt_id, merchant, date, subtotal, tax, total
Sample data (自带 5 张，3 张对得上，2 张对不上):
  R001  100.00 + 8.00  = 108.00  对得上
  R002   59.50 + 4.76  =  64.26  对得上
  R003  120.00 + 9.60  = 128.00  对不上，少了 1.60
  R004   45.00 + 0.00  =  45.00  对得上（免税）
  R005  200.00 + 16.00 = 216.05  对不上，多了 0.05

Needs: openpyxl (for .xlsx output). CSV output needs only the standard library.
"""

import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

TOLERANCE = Decimal("0.01")

SAMPLE_ROWS = [
    # receipt_id, merchant, date, subtotal, tax, total
    ("R001", "超市 A", "2026-12-01", "100.00", "8.00", "108.00"),
    ("R002", "便利店 B", "2026-12-02", "59.50", "4.76", "64.26"),
    ("R003", "餐厅 C", "2026-12-03", "120.00", "9.60", "128.00"),
    ("R004", "书店 D", "2026-12-04", "45.00", "0.00", "45.00"),
    ("R005", "五金店 E", "2026-12-05", "200.00", "16.00", "216.05"),
]

HEADER = ["receipt_id", "merchant", "date", "subtotal", "tax", "total"]


def parse_money(value, field, receipt_id):
    try:
        return Decimal(str(value).strip())
    except (InvalidOperation, AttributeError):
        raise ValueError(f"{receipt_id}: {field} 不是有效金额: {value!r}")


def check_rows(rows):
    """Return list of dicts with expected total, diff and flag."""
    checked = []
    for row in rows:
        rid = row["receipt_id"]
        subtotal = parse_money(row["subtotal"], "subtotal", rid)
        tax = parse_money(row["tax"], "tax", rid)
        total = parse_money(row["total"], "total", rid)
        expected = subtotal + tax
        diff = total - expected
        flagged = abs(diff) > TOLERANCE
        if flagged:
            reason = (f"合计 {total} 与小计+税 {expected} 差 {diff}，"
                      f"超出允许误差 {TOLERANCE}")
        else:
            reason = ""
        checked.append({
            "receipt_id": rid, "merchant": row["merchant"], "date": row["date"],
            "subtotal": subtotal, "tax": tax, "total": total,
            "expected": expected, "diff": diff,
            "ok": not flagged, "reason": reason,
        })
    return checked


def write_xlsx(path, checked):
    import openpyxl
    from openpyxl.styles import Font, PatternFill
    red_fill = PatternFill("solid", fgColor="FFC7CE")
    red_font = Font(color="9C0006")
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "明细"
    ws.append(["收据号", "商家", "日期", "小计", "税", "合计",
               "期望合计(小计+税)", "误差", "是否对得上", "原因"])
    for r in checked:
        row_idx = ws.max_row + 1
        ws.append([r["receipt_id"], r["merchant"], r["date"],
                   float(r["subtotal"]), float(r["tax"]), float(r["total"]),
                   float(r["expected"]), float(r["diff"]),
                   "对得上" if r["ok"] else "对不上", r["reason"]])
        if not r["ok"]:
            for cell in ws[row_idx]:
                cell.fill = red_fill
                cell.font = red_font
    ws2 = wb.create_sheet("对不上清单")
    ws2.append(["收据号", "商家", "日期", "小计", "税", "合计",
                "期望合计(小计+税)", "误差", "原因"])
    for r in checked:
        if not r["ok"]:
            ws2.append([r["receipt_id"], r["merchant"], r["date"],
                        float(r["subtotal"]), float(r["tax"]), float(r["total"]),
                        float(r["expected"]), float(r["diff"]), r["reason"]])
    if not any(not r["ok"] for r in checked):
        ws2.append(["全部对得上，无需处理"])
    wb.save(path)


def write_csv(path, checked):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["明细"])
        w.writerow(["收据号", "商家", "日期", "小计", "税", "合计",
                    "期望合计(小计+税)", "误差", "是否对得上", "原因"])
        for r in checked:
            w.writerow([r["receipt_id"], r["merchant"], r["date"],
                        str(r["subtotal"]), str(r["tax"]), str(r["total"]),
                        str(r["expected"]), str(r["diff"]),
                        "对得上" if r["ok"] else "对不上", r["reason"]])
        w.writerow([])
        w.writerow(["对不上清单"])
        w.writerow(["收据号", "商家", "日期", "误差", "原因"])
        for r in checked:
            if not r["ok"]:
                w.writerow([r["receipt_id"], r["merchant"], r["date"],
                            str(r["diff"]), r["reason"]])


def main():
    parser = argparse.ArgumentParser(description="收据合计核对：小计 + 税 = 合计，对不上标红。")
    parser.add_argument("input", nargs="?", help="input .csv file")
    parser.add_argument("--output", "-o", help="output .xlsx or .csv file")
    parser.add_argument("--make-sample", action="store_true",
                        help="create sample_data/sample_receipts.csv and exit")
    args = parser.parse_args()

    base = Path(__file__).parent
    if args.make_sample:
        out = base / "sample_data" / "sample_receipts.csv"
        out.parent.mkdir(parents=True, exist_ok=True)
        with open(out, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(HEADER)
            w.writerows(SAMPLE_ROWS)
        print(f"Sample CSV saved to: {out}")
        return 0

    if not args.input:
        parser.error("please give a CSV file, or use --make-sample")
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        return 1

    with open(input_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    checked = check_rows(rows)
    flagged = [r for r in checked if not r["ok"]]

    output_path = Path(args.output) if args.output else \
        input_path.with_suffix(".xlsx")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.suffix.lower() == ".csv":
        write_csv(output_path, checked)
    else:
        try:
            write_xlsx(output_path, checked)
        except ImportError:
            print("Error: .xlsx output needs openpyxl. Install it with:\n"
                  "  pip install openpyxl", file=sys.stderr)
            return 1

    print(f"Receipts checked: {len(checked)}   "
          f"OK: {len(checked) - len(flagged)}   Mismatch: {len(flagged)}")
    for r in flagged:
        print(f"  - {r['receipt_id']} {r['merchant']}: {r['reason']}")
    print(f"Saved to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
