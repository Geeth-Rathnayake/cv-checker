"""Academic and professional qualification extraction interfaces."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True, slots=True)
class ExtractedQualification:
    """Structured academic degree, diploma, or certification."""

    title: str
    level: str
    field_of_study: str = ""
    institution: str = ""
    completion_year: int | None = None
    evidence_excerpt: str = ""


@dataclass(frozen=True, slots=True)
class QualificationExtractionResult:
    """Collection of qualifications extracted from a CV."""

    qualifications: tuple[ExtractedQualification, ...] = field(default_factory=tuple)


class QualificationExtractor(Protocol):
    """Contract for extracting educational qualifications and certifications."""

    def extract(self, text: str) -> QualificationExtractionResult:
        """Extract structured qualification entries from text."""
        ...
