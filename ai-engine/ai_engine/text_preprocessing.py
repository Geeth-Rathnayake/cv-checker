"""Text normalization and section segmentation interfaces."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True, slots=True)
class PreprocessedText:
    """Normalized text and detected resume sections."""

    normalized_text: str
    sections: dict[str, str] = field(default_factory=dict)
    language: str = "en"


class TextPreprocessor(Protocol):
    """Contract for cleaning raw CV text and identifying sections."""

    def preprocess(self, raw_text: str) -> PreprocessedText:
        """Normalize whitespace, encoding artifacts, and section boundaries."""
        ...
