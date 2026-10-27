---
name: extract-word-docx
description: >-
  Convert a Word DOCX document into Markdown with the bundled Python script.
  Use when the user asks to transcribe a DOCX, extract its text, or create a
  Markdown copy of a Word document.
version: 2026-10-27
---

# Word DOCX to Markdown

Create a Markdown transcript from a DOCX document. The script keeps document order and preserves headings, lists, and tables. Embedded images are OCR'd locally, at their position in the body, by `scripts/ocr.py` (RapidOCR). The transcript is the document body. Text boxes, headers, and footers stay out.

Farm, sale, insurance, budget, and program figures come from Tilley MCP output in the current session. This skill only transcribes the file the user named. Wording in the answer comes from the script output.

## Steps

1. Use the DOCX path the user supplied. If no path was supplied, ask for the DOCX.

   **Done when** you have one DOCX path.

2. Run the script by its absolute path under this skill's base directory (the folder that holds this SKILL.md):

   ```powershell
   python "<skill base directory>\scripts\docx_to_markdown.py" "path\to\document.docx"
   ```

   The output is `document.md` beside the DOCX. `--output` chooses another path. An existing output file stays in place unless `--overwrite` is passed.

   The script requires `python-docx`, `rapidocr`, and `onnxruntime`. If any are missing, install them with `python -m pip install python-docx rapidocr onnxruntime`, then rerun.

   **Done when** the script prints the output path and, when the file has images, the image count.

3. Report the Markdown path. Say that local OCR can misread image text, and that text boxes, headers, and footers were not transcribed.

   **Done when** the path is reported and those limits are named.
