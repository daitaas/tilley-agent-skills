---
name: extract-pdf
description: >-
  Convert a PDF's selectable text into a page-preserving Markdown transcript
  with the bundled Python script. Use when the user asks to transcribe a PDF,
  extract its text, or create a Markdown copy of a PDF.
version: 2026-10-27
---

# PDF to Markdown

Create a Markdown transcript from a PDF's embedded text. The bundled script keeps each page in its own section and marks a page that has no extractable text. It reads selectable text. A scanned page stays marked so a later OCR pass can cover it.

Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. This skill only transcribes the file the user named. Wording in the answer comes from the script output.

## Steps

1. Use the PDF path the user supplied. If no path was supplied, ask for the PDF.

   **Done when** you have one PDF path.

2. Run the script by its absolute path under this skill's base directory (the folder that holds this SKILL.md):

   ```powershell
   python "<skill base directory>\scripts\pdf_to_markdown.py" "path\to\document.pdf"
   ```

   The output is `document.md` beside the PDF. `--output` chooses another path. `--pages "1,3-5"` selects pages. `--tables` renders detected tables as Markdown tables, and a page with no detected table falls back to text. An existing output file stays in place unless `--overwrite` is passed.

   The script requires `pypdf`. Table mode also requires `pdfplumber`. If either is missing, install it with `python -m pip install pypdf` or `python -m pip install pdfplumber`, then rerun.

   **Done when** the script prints the page count and the output path.

3. Report the Markdown path. Name every page the script marks as having no extractable text, and say that page still needs OCR.

   **Done when** the path is reported and every page without extractable text is named.
