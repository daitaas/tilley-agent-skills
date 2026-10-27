---
name: extract-excel
description: >-
  Export an Excel workbook (XLSX/XLSM) to TSV files (data) or one Markdown file
  per sheet (notes or layout) with the bundled Python script. Use when the user
  asks to read, convert, or extract a spreadsheet.
version: 2026-10-27
---

# Excel export

The script decides whether the workbook is **data** or **notes** by fixed rules, then exports it. Formula cells export their saved results, so values arrive already rendered.

Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. This skill only transcribes the file the user named. Wording in the answer comes from the script output.

## Steps

1. Use the workbook path the user supplied. If none was supplied, ask for it. Resave `.xls` and `.xlsb` as `.xlsx` first.

   **Done when** you have one `.xlsx` or `.xlsm` path.

2. Run the script by its absolute path under this skill's base directory (the folder that holds this SKILL.md):

   ```powershell
   python "<skill base directory>\scripts\excel_export.py" "path\to\book.xlsx"
   ```

   - **data** writes `book.tsv` for a single non-empty sheet, or `book-<sheet name>.tsv` per sheet, and prints which sheet each file holds. A title banner above the header is dropped (and printed). A blank header name over a full column becomes `col_<letter>`.
   - **notes** writes one file per sheet, `book-<sheet name>.md`. Each file holds the workbook's named ranges, then that sheet's layout grid (column letters, row numbers), merged cells, a formula table (cell, formula, rendered value), and comments.

   Output lands beside the workbook. `--output-dir` picks another folder. Existing files stay in place unless `--overwrite` is passed.

   The script requires `openpyxl`. If it is missing, run `python -m pip install openpyxl`, then rerun.

   **Done when** the script prints `VERDICT:` and the output paths, or a skip line for a file that already exists.

3. Report the verdict, the output paths, and every script warning. A warning about formula cells with no cached value means those cells exported blank. Tell the user to open and save the workbook in Excel, then rerun.

   **Done when** the verdict, every output path, and every warning are in the report.

## Data or notes

A sheet is **data** when it is a header row followed by one record per row, and nothing else. A **title banner** (up to two leading rows holding a single cell each, merged or not) sits above the header and is ignored. It is **notes** when any rule below fails, and the script prints each failed rule as the reason. The workbook is **notes** if any non-empty sheet is notes: Markdown holds tables too, while TSV drops layout.

| Rule | Fails (notes) when |
|---|---|
| `merged` | a merged range reaches below the header row (merges in the banner or header row are decoration) |
| `blocks` | a fully blank row or column sits inside the table |
| `header` | a header name is non-text or duplicated, or blank over a column filled in under 80% of records (a blank name over a full column passes) |
| `records` | no rows sit below the header |
| `types` | under 90% of a column's values share one type (number, text, date, bool) |
| `formulas` | a column mixes formulas with constants, or its formulas differ once translated down the column (a total row, a one-off calculation) |
| `sparse` | under 80% of records fill at least half the columns |

To see the verdict without exporting, add `--mode classify`. To override it, add `--mode data` or `--mode notes`, and say so in the report.
