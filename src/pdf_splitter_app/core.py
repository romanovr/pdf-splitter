from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader, PdfWriter


class PdfSplitError(Exception):
    """Raised when splitting a PDF fails."""


def split_pdf_into_two_page_chunks(source_path: Path, output_dir: Path) -> int:
    """Split *source_path* into PDF files with 2 pages each.

    Returns created chunk count.
    """
    if not source_path.exists() or source_path.suffix.lower() != ".pdf":
        raise PdfSplitError("Source file must be an existing PDF.")

    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        reader = PdfReader(str(source_path))
    except Exception as exc:  # pragma: no cover
        raise PdfSplitError(f"Failed to read PDF: {exc}") from exc

    total_pages = len(reader.pages)
    if total_pages == 0:
        raise PdfSplitError("Source PDF has no pages.")

    chunk_count = 0
    for start_idx in range(0, total_pages, 2):
        writer = PdfWriter()
        writer.add_page(reader.pages[start_idx])

        next_idx = start_idx + 1
        if next_idx < total_pages:
            writer.add_page(reader.pages[next_idx])

        chunk_count += 1
        output_path = output_dir / f"chunk_{chunk_count:03d}.pdf"
        with output_path.open("wb") as fp:
            writer.write(fp)

    return chunk_count
