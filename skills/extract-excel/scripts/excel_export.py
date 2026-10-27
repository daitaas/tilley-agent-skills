#!/usr/bin/env python
"""Export an Excel workbook as TSV files (data) or one Markdown file per sheet (notes/layout).

The data-or-notes verdict is computed here by fixed rules (see classify_sheet).
"""

import argparse
import csv
import datetime as dt
import re
import sys
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.formula.translate import Translator
from openpyxl.utils import get_column_letter

TYPE_UNIFORMITY = 0.9
ROW_FILL_SHARE = 0.8
BANNER_MAX_ROWS = 2


def render(value):
    if value is None:
        return ""
    if isinstance(value, dt.datetime):
        return value.date().isoformat() if value.time() == dt.time(0) else value.isoformat(sep=" ")
    if isinstance(value, (dt.date, dt.time)):
        return value.isoformat()
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def is_formula(value):
    return isinstance(value, str) and value.startswith("=")


def filled(ws_v, ws_f, r, c):
    """A cell counts as filled when it holds a value or a formula (formulas may lack a cached value)."""
    return bool(render(ws_v.cell(r, c).value).strip()) or is_formula(ws_f.cell(r, c).value)


def used_box(ws_v, ws_f):
    """(first_row, last_row, first_col, last_col) of filled cells; openpyxl dimensions can overshoot."""
    rows, cols = [], []
    for row in ws_f.iter_rows():
        for c in row:
            if filled(ws_v, ws_f, c.row, c.column):
                rows.append(c.row)
                cols.append(c.column)
    if not rows:
        return None
    return min(rows), max(rows), min(cols), max(cols)


def kind(value):
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, (dt.datetime, dt.date, dt.time)):
        return "date"
    return "text"


def split_banner(ws_v, ws_f, box):
    """Peel leading title rows (a single filled cell above a wider header) off the used box."""
    r1, r2, c1, c2 = box
    banner = []
    while len(banner) < BANNER_MAX_ROWS and r1 < r2 and c2 > c1:
        cells = [c for c in range(c1, c2 + 1) if filled(ws_v, ws_f, r1, c)]
        if len(cells) != 1:
            break
        banner.append(render(ws_v.cell(r1, cells[0]).value).strip())
        r1 += 1
    return (r1, r2, c1, c2), banner


def classify_sheet(ws_v, ws_f, box):
    """Return (verdict, reasons). DATA means: a header row, then one record per row, nothing else.

    A title banner (up to BANNER_MAX_ROWS leading rows holding one cell each) is ignored.
    Every failed rule is a reason the sheet is NOTES:
      merged    a merged range reaching below the header row (merges in the banner or
                header row are decoration)
      blocks    a fully blank row or column inside the table
      header    a non-text name, a duplicate name, or a blank name over a column that
                is not filled in most records (a blank name over a full column is allowed)
      records   no rows below the header
      types     a column mixes value types (under 90% share one type)
      formulas  a column mixes formulas with constants, or its formulas differ once
                translated down the column (a total row, a one-off calculation)
      sparse    under 80% of records fill at least half the columns
    """
    (r1, r2, c1, c2), _banner = split_banner(ws_v, ws_f, box)
    n_cols = c2 - c1 + 1
    reasons = []

    below_header = [m for m in ws_f.merged_cells.ranges if m.max_row > r1]
    if below_header:
        reasons.append(f"merged: {len(below_header)} merged range(s) reach below the header row")

    blank_rows = [r for r in range(r1, r2 + 1) if not any(filled(ws_v, ws_f, r, c) for c in range(c1, c2 + 1))]
    blank_cols = [get_column_letter(c) for c in range(c1, c2 + 1) if not any(filled(ws_v, ws_f, r, c) for r in range(r1, r2 + 1))]
    if blank_rows or blank_cols:
        reasons.append(f"blocks: blank row(s) {blank_rows[:5]} / column(s) {blank_cols[:5]} inside the range")

    body = range(r1 + 1, r2 + 1)
    names = [ws_v.cell(r1, c).value for c in range(c1, c2 + 1)]
    texts = [n.strip().lower() for n in names if isinstance(n, str) and n.strip()]
    bad_header = len(set(texts)) != len(texts)
    for c, name in zip(range(c1, c2 + 1), names):
        if isinstance(name, str) and name.strip():
            continue
        if name is not None and render(name).strip():
            bad_header = True
        elif not body or sum(filled(ws_v, ws_f, r, c) for r in body) / len(body) < ROW_FILL_SHARE:
            bad_header = True
    if bad_header:
        reasons.append(f"header: row {r1} has a non-text or duplicate name, or a blank name over a sparse column")

    if r2 == r1:
        reasons.append("records: no rows below the header")
        return "notes", reasons

    for c in range(c1, c2 + 1):
        letter = get_column_letter(c)
        values = [ws_v.cell(r, c).value for r in body if ws_v.cell(r, c).value is not None]
        if values:
            kinds = [kind(v) for v in values]
            share = max(kinds.count(k) for k in set(kinds)) / len(kinds)
            if share < TYPE_UNIFORMITY:
                reasons.append(f"types: column {letter} mixes {sorted(set(kinds))}")
        formulas = [(r, ws_f.cell(r, c).value) for r in body if is_formula(ws_f.cell(r, c).value)]
        if formulas:
            constants = [r for r in body if ws_f.cell(r, c).value is not None and not is_formula(ws_f.cell(r, c).value)]
            if constants:
                reasons.append(f"formulas: column {letter} mixes formulas and constants")
                continue
            first_row, first_formula = formulas[0]
            origin = f"{letter}{first_row}"
            for r, f in formulas[1:]:
                try:
                    same = Translator(first_formula, origin=origin).translate_formula(f"{letter}{r}") == f
                except Exception:
                    same = False
                if not same:
                    reasons.append(f"formulas: column {letter} formulas differ down the column (first at {letter}{r})")
                    break

    need = max(1, -(-n_cols // 2))
    full = sum(1 for r in body if sum(filled(ws_v, ws_f, r, c) for c in range(c1, c2 + 1)) >= need)
    if full / len(body) < ROW_FILL_SHARE:
        reasons.append(f"sparse: only {full} of {len(body)} records fill half the columns")

    return ("notes" if reasons else "data"), reasons


def load(path):
    wb_v = load_workbook(path, data_only=True)
    wb_f = load_workbook(path, data_only=False)
    missing = 0
    for ws_f in wb_f.worksheets:
        ws_v = wb_v[ws_f.title]
        for row in ws_f.iter_rows():
            for c in row:
                if is_formula(c.value) and ws_v[c.coordinate].value is None:
                    missing += 1
    if missing:
        print(
            f"WARNING: {missing} formula cell(s) have no cached value (workbook never calculated "
            "in Excel) and export blank. Open and save in Excel, then rerun.",
            file=sys.stderr,
        )
    return wb_v, wb_f


def classify_workbook(wb_v, wb_f, report=True):
    """Notes if any non-empty sheet is notes: Markdown holds tables too, TSV drops layout."""
    verdicts = []
    for ws_f in wb_f.worksheets:
        ws_v = wb_v[ws_f.title]
        box = used_box(ws_v, ws_f)
        if box is None:
            if report:
                print(f"- {ws_f.title!r}: empty (skipped)")
            continue
        verdict, reasons = classify_sheet(ws_v, ws_f, box)
        verdicts.append(verdict)
        if report:
            r1, r2, c1, c2 = box
            rng = f"{get_column_letter(c1)}{r1}:{get_column_letter(c2)}{r2}"
            print(f"- {ws_f.title!r} [{ws_f.sheet_state}] {rng}: {verdict.upper()}")
            for title in split_banner(ws_v, ws_f, box)[1]:
                print(f"    banner (ignored): {title!r}")
            for reason in reasons:
                print(f"    {reason}")
    if not verdicts:
        sys.exit("Workbook has no content.")
    overall = "notes" if "notes" in verdicts else "data"
    if report:
        print(f"VERDICT: {overall.upper()}")
    return overall


def export_tsv(wb_v, wb_f, path, out_dir, overwrite):
    sheets = [(ws_v, used_box(ws_v, wb_f[ws_v.title])) for ws_v in wb_v.worksheets]
    sheets = [(ws, box) for ws, box in sheets if box]
    taken = set()
    for ws, box in sheets:
        (r1, r2, c1, c2), banner = split_banner(ws, wb_f[ws.title], box)
        if len(sheets) == 1:
            name = f"{path.stem}.tsv"
        else:
            name = sheet_filename(path.stem, ws.title, taken, ".tsv")
        target = out_dir / name
        if target.exists() and not overwrite:
            print(f"SKIP (exists, use --overwrite): {target}", file=sys.stderr)
            continue
        with open(target, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t", lineterminator="\n")
            for row in ws.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2):
                cells = [render(c.value) for c in row]
                if row[0].row == r1:
                    cells = [v or f"col_{get_column_letter(c1 + i)}" for i, v in enumerate(cells)]
                w.writerow(cells)
        note = f"; banner dropped: {banner}" if banner else ""
        print(f"{target}  <- sheet {ws.title!r} ({r2 - r1 + 1} rows x {c2 - c1 + 1} cols{note})")


def md_cell(value):
    return render(value).replace("|", "\\|").replace("\r\n", "<br>").replace("\n", "<br>")


def sheet_filename(stem, title, taken, ext=".md"):
    slug = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", title).strip(" .") or "sheet"
    name = f"{stem}-{slug}{ext}"
    n = 2
    while name.lower() in taken:
        name = f"{stem}-{slug}-{n}{ext}"
        n += 1
    taken.add(name.lower())
    return name


def export_md(wb_v, wb_f, path, out_dir, overwrite):
    names = list(wb_f.defined_names.items())
    taken = set()
    for ws_f in wb_f.worksheets:
        target = out_dir / sheet_filename(path.stem, ws_f.title, taken)
        if target.exists() and not overwrite:
            print(f"SKIP (exists, use --overwrite): {target}", file=sys.stderr)
            continue
        lines = [f"# {path.name}", ""]
        if names:
            lines += ["## Named ranges", ""]
            lines += [f"- `{n}` = `{d.attr_text}`" for n, d in names]
            lines.append("")
        write_sheet_md(lines, wb_v, ws_f)
        target.write_text("\n".join(lines), encoding="utf-8")
        print(f"{target}  <- sheet {ws_f.title!r}")


def write_sheet_md(lines, wb_v, ws_f):
    ws_v = wb_v[ws_f.title]
    box = used_box(ws_v, ws_f)
    state = "" if ws_f.sheet_state == "visible" else f" ({ws_f.sheet_state})"
    lines += [f"## Sheet: {ws_f.title}{state}", ""]
    if box is None:
        lines += ["_Empty._", ""]
        return
    r1, r2, c1, c2 = box
    lines.append(f"Used range: `{get_column_letter(c1)}{r1}:{get_column_letter(c2)}{r2}`")
    merged = [str(m) for m in ws_f.merged_cells.ranges]
    if merged:
        lines += ["", "Merged cells: " + ", ".join(f"`{m}`" for m in merged)]
    header = ["Row"] + [get_column_letter(c) for c in range(c1, c2 + 1)]
    lines += ["", "### Layout", "", "| " + " | ".join(header) + " |", "|" + "|".join(["---"] * len(header)) + "|"]
    for r in range(r1, r2 + 1):
        cells = [md_cell(ws_v.cell(r, c).value) for c in range(c1, c2 + 1)]
        if any(cells):
            lines.append("| " + " | ".join([str(r)] + cells) + " |")
    formulas, comments = [], []
    for row in ws_f.iter_rows(min_row=r1, max_row=r2, min_col=c1, max_col=c2):
        for c in row:
            if is_formula(c.value):
                formulas.append((c.coordinate, c.value.replace("|", "\\|"), md_cell(ws_v[c.coordinate].value)))
            if c.comment:
                comments.append((c.coordinate, c.comment.text.strip().replace("\n", " ")))
    if formulas:
        lines += ["", "### Formulae", "", "| Cell | Formula | Value |", "|---|---|---|"]
        lines += [f"| {coord} | `{f}` | {v} |" for coord, f, v in formulas]
    if comments:
        lines += ["", "### Comments", ""]
        lines += [f"- `{coord}`: {text}" for coord, text in comments]
    lines.append("")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("xlsx", type=Path)
    p.add_argument(
        "--mode",
        choices=["auto", "classify", "data", "notes"],
        default="auto",
        help="auto: classify, then export (default); classify: verdict only; data/notes: force an export",
    )
    p.add_argument("--output-dir", type=Path, help="Default: beside the workbook")
    p.add_argument("--overwrite", action="store_true")
    a = p.parse_args()
    if not a.xlsx.is_file():
        sys.exit(f"Not found: {a.xlsx}")
    if a.xlsx.suffix.lower() not in {".xlsx", ".xlsm"}:
        sys.exit("Only .xlsx/.xlsm are supported; resave .xls/.xlsb as .xlsx first.")

    wb_v, wb_f = load(a.xlsx)
    mode = a.mode
    if mode in {"auto", "classify"}:
        verdict = classify_workbook(wb_v, wb_f)
        if mode == "classify":
            return
        mode = verdict
    out_dir = a.output_dir or a.xlsx.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    if mode == "data":
        export_tsv(wb_v, wb_f, a.xlsx, out_dir, a.overwrite)
    else:
        export_md(wb_v, wb_f, a.xlsx, out_dir, a.overwrite)


if __name__ == "__main__":
    main()
