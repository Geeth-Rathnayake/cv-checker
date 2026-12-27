"""Work experience extraction interfaces."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True, slots=True)
class ExtractedExperience:
    """Structured employment or project experience entry."""

    role_title: str
    organization: str = ""
    duration_months: int | None = None
    evidence_excerpt: str = ""


@dataclass(frozen=True, slots=True)
class ExperienceExtractionResult:
    """Aggregated work experience summary extracted from a CV."""

    entries: tuple[ExtractedExperience, ...] = field(default_factory=tuple)
    estimated_total_months: int = 0


class ExperienceExtractor(Protocol):
    """Contract for extracting employment history and duration estimates."""

    def extract(self, text: str) -> ExperienceExtractionResult:
        """Extract structured work experience entries from text."""
        ...
