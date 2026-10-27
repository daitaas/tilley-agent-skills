#!/usr/bin/env python3
"""Extract a Word DOCX document's body text into Markdown."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from zipfile import BadZipFile

from ocr import ocr_image_bytes

try:
    from docx import Document
    from docx.document import Document as DocumentObject
    from docx.oxml.text.paragraph import CT_P
    from docx.oxml.table import CT_Tbl
    from docx.oxml.ns import qn
    from docx.opc.exceptions import PackageNotFoundError
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
except ImportError:
    print(
        "Missing dependency: python-docx. Install it with: "
        "python -m pip install python-docx",
        file=sys.stderr,
    )
    raise SystemExit(2)


def document_blocks(document: DocumentObject):
    for block in document.element.body.iterchildren():
        if isinstance(block, CT_P):
            yield Paragraph(block, document)
        elif isinstance(block, CT_Tbl):
            yield Table(block, document)


def markdown_table(table: Table) -> str:
    rows = [
        [re.sub(r"\s+", " ", cell.text).strip().replace("|", r"\|") for cell in row.cells]
        for row in table.rows
    ]
    if not rows:
        return ""

    width = max(map(len, rows))
    normalized = [row + [""] * (width - len(row)) for row in rows]
    lines = [
        "| " + " | ".join(normalized[0]) + " |",
        "| " + " | ".join("---" for _ in normalized[0]) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in normalized[1:])
    return "\n".join(lines)


def markdown_paragraph(paragraph: Paragraph) -> str:
    text = paragraph.text.strip()
    if not text:
        return ""

    style = paragraph.style.name.casefold() if paragraph.style else ""
    heading = re.fullmatch(r"heading\s*(\d+)", style)
    if style == "title":
        return f"# {text}"
    if heading:
        level = min(int(heading.group(1)), 6)
        return f"{'#' * level} {text}"

    if style.startswith("list bullet"):
        marker = "-"
    elif style.startswith("list number"):
        marker = "1."
    else:
        marker = ""

    text = text.replace("\t", "    ").replace("\n", "  \n")
    return f"{marker} {text}" if marker else text


def image_relationships(document: DocumentObject) -> dict[str, object]:
    image_rels = {
        rel_id: rel
        for rel_id, rel in document.part.rels.items()
        if rel.reltype == RT.IMAGE
    }
    return image_rels


def image_text(block, image_rels: dict[str, object], index: int) -> tuple[list[str], int]:
    element = block._p if isinstance(block, Paragraph) else block._tbl
    sections = []
    for blip in element.iter(qn("a:blip")):
        rel_id = blip.get(qn("r:embed"))
        if rel_id not in image_rels:
            continue
        index += 1
        part = image_rels[rel_id].target_part
        text = ocr_image_bytes(part.blob, Path(str(part.partname)).suffix)
        sections.extend(
            (
                f">> Text from image {index}",
                text or "[No text detected.]",
                f">> End image {index}",
            )
        )
    return sections, index


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract a Word DOCX document's body text into Markdown."
    )
    parser.add_argument("docx", type=Path, help="source DOCX document")
    parser.add_argument(
        "-o", "--output", type=Path, help="Markdown output path (default: beside DOCX)"
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="replace the output file if it already exists",
    )
    args = parser.parse_args()

    source = args.docx
    if not source.is_file():
        parser.error(f"DOCX not found: {source}")

    output = args.output or source.with_suffix(".md")
    if source.resolve() == output.resolve():
        parser.error("output path must not be the source DOCX")
    if output.exists() and not args.overwrite:
        parser.error(f"output already exists: {output} (use --overwrite to replace it)")

    try:
        document = Document(str(source))
    except (BadZipFile, PackageNotFoundError, OSError) as error:
        parser.error(f"could not read DOCX: {error}")

    sections = [f"# {source.stem}", "", f"Source: `{source.name}`"]
    image_rels = image_relationships(document)
    image_count = 0
    try:
        for block in document_blocks(document):
            content = markdown_table(block) if isinstance(block, Table) else markdown_paragraph(block)
            if content:
                sections.extend(("", content))
            image_sections, image_count = image_text(block, image_rels, image_count)
            if image_sections:
                sections.extend(("", *image_sections))
    except RuntimeError as error:
        parser.error(str(error))

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(sections) + "\n", encoding="utf-8")
    suffix = f" ({image_count} images OCR'd)" if image_count else ""
    print(f"Wrote {output}{suffix}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
