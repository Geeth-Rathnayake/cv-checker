"""Skill extraction interface for candidate resumes and vacancy descriptions."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True, slots=True)
class ExtractedSkill:
    """Normalized skill mention with supporting evidence span."""

    canonical_name: str
    matched_surface_form: str
    category: str = "unspecified"
    confidence: float = 0.0
    evidence_excerpt: str = ""


@dataclass(frozen=True, slots=True)
class SkillExtractionResult:
    """Collection of skills extracted from a document."""

    skills: tuple[ExtractedSkill, ...] = field(default_factory=tuple)


class SkillExtractor(Protocol):
    """Contract for identifying technical and domain skills from text."""

    def extract(self, text: str) -> SkillExtractionResult:
        """Extract normalized skills and evidence excerpts from text."""
        ...
