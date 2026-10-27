"""Shared local RapidOCR helper."""

from __future__ import annotations

from functools import lru_cache
import tempfile
from pathlib import Path


@lru_cache(maxsize=1)
def _engine():
    try:
        from rapidocr import RapidOCR
    except ImportError as error:
        raise RuntimeError(
            "RapidOCR is required to extract text from images. "
            "Install it with: python -m pip install rapidocr onnxruntime"
        ) from error
    return RapidOCR()


def ocr_image_bytes(image: bytes, suffix: str = ".png") -> str:
    with tempfile.TemporaryDirectory(prefix="extract-image-") as temp_dir:
        image_path = Path(temp_dir) / f"image{suffix}"
        image_path.write_bytes(image)
        result = _engine()(str(image_path))
    return "\n".join(result.txts or ())


def ocr_image_file(image_path: Path) -> str:
    if not image_path.is_file():
        raise FileNotFoundError(f"Image not found: {image_path}")
    return ocr_image_bytes(image_path.read_bytes(), image_path.suffix)
