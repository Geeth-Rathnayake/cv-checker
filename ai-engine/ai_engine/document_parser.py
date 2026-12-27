"""Document parsing interface for PDF and DOCX CV files."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True, slots=True)
class ParsedDocument:
    """Structured text extracted from a CV document."""

    source_path: Path
    file_type: str
    raw_text: str
    page_count: int
    warnings: tuple[str, ...] = field(default_factory=tuple)


class DocumentParser(Protocol):
    """Contract for extracting raw text from supported CV formats."""

    def parse(self, file_path: Path) -> ParsedDocument:
        """Extract raw text and metadata from a local PDF or DOCX file."""
        ...
