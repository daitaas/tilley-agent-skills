#!/usr/bin/env python3
"""Extract a PDF's selectable text into a page-preserving Markdown file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print(
        "Missing dependency: pypdf. Install it with: "
        "python -m pip install pypdf",
        file=sys.stderr,
    )
    raise SystemExit(2)


def parse_pages(selection: str | None, page_count: int, parser: argparse.ArgumentParser) -> list[int]:
    if selection is None:
        return list(range(1, page_count + 1))

    pages = set()
    try:
        for part in selection.split(","):
            bounds = part.strip().split("-", maxsplit=1)
            start = int(bounds[0])
            end = int(bounds[1]) if len(bounds) == 2 else start
            if start < 1 or end < start or end > page_count:
                raise ValueError
            pages.update(range(start, end + 1))
    except ValueError:
        parser.error(f"invalid page selection {selection!r}; use values like 1,3-5")
    return sorted(pages)


def markdown_table(rows: list[list[str | None]]) -> str:
    if not rows:
        return ""

    def clean(cell: str | None) -> str:
        return re.sub(r"\s+", " ", cell or "").strip().replace("|", r"\|")

    width = max(map(len, rows))
    normalized = [[clean(cell) for cell in row] + [""] * (width - len(row)) for row in rows]
    header = normalized[0]
    lines = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join("---" for _ in header) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in normalized[1:])
    return "\n".join(lines)


def markdown_text(text: str) -> str:
    return "\n".join(
        re.sub(r"^(\s*)\u2022\s*", r"\1- ", line.rstrip())
        for line in text.strip().splitlines()
    )


def extract_tables(page) -> str | None:
    tables = page.find_tables()
    if not tables:
        return None

    sections = []
    last_bottom = 0
    for table in tables:
        _, top, _, bottom = table.bbox
        if top > last_bottom:
            context = page.crop((0, last_bottom, page.width, top)).extract_text()
            if context and context.strip():
                sections.append(markdown_text(context))
        rendered = markdown_table(table.extract())
        if rendered:
            sections.append(rendered)
        last_bottom = bottom

    if last_bottom < page.height:
        context = page.crop((0, last_bottom, page.width, page.height)).extract_text()
        if context and context.strip():
            sections.append(markdown_text(context))
    return "\n\n".join(sections)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract a PDF's text into Markdown, one section per page."
    )
    parser.add_argument("pdf", type=Path, help="source PDF")
    parser.add_argument(
        "-o", "--output", type=Path, help="Markdown output path (default: beside PDF)"
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="replace the output file if it already exists",
    )
    parser.add_argument(
        "--pages",
        help="1-indexed pages or ranges to include, e.g. 1,3-5",
    )
    parser.add_argument(
        "--tables",
        action="store_true",
        help="detect PDF tables and render them as Markdown tables",
    )
    args = parser.parse_args()

    source = args.pdf
    if not source.is_file():
        parser.error(f"PDF not found: {source}")

    output = args.output or source.with_suffix(".md")
    if source.resolve() == output.resolve():
        parser.error("output path must not be the source PDF")
    if output.exists() and not args.overwrite:
        parser.error(f"output already exists: {output} (use --overwrite to replace it)")

    reader = PdfReader(str(source))
    if reader.is_encrypted:
        parser.error("PDF is encrypted; provide an unencrypted copy")
    selected_pages = parse_pages(args.pages, len(reader.pages), parser)

    table_pdf = None
    if args.tables:
        try:
            import pdfplumber
        except ImportError:
            parser.error(
                "table extraction requires pdfplumber; install it with: "
                "python -m pip install pdfplumber"
            )
        table_pdf = pdfplumber.open(str(source))

    sections = [f"# {source.stem}", "", f"Source: `{source.name}`"]
    pages_without_text = []
    for page_number in selected_pages:
        page = reader.pages[page_number - 1]
        text = None
        if table_pdf is not None:
            text = extract_tables(table_pdf.pages[page_number - 1])
        if text is None:
            text = markdown_text(page.extract_text() or "")
        sections.extend(("", "---", "", f"## Page {page_number}", ""))
        if text:
            sections.append(text)
        else:
            sections.append("*No extractable text on this page; it may require OCR.*")
            pages_without_text.append(page_number)

    if table_pdf is not None:
        table_pdf.close()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(sections) + "\n", encoding="utf-8")
    print(f"Wrote {output} ({len(selected_pages)} pages).")
    if pages_without_text:
        print(
            "Pages without extractable text (OCR may be needed): "
            + ", ".join(map(str, pages_without_text)),
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
