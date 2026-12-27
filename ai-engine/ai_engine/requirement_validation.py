"""Vacancy requirement validation interface for transparent decision support."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True, slots=True)
class RequirementCheckItem:
    """Outcome of checking a single vacancy criterion against CV evidence."""

    criterion: str
    category: str
    status: str  # e.g., "met", "partial", "unverified"
    evidence_excerpt: str = ""


@dataclass(frozen=True, slots=True)
class RequirementValidationReport:
    """Structured checklist summarizing criteria coverage for HR review."""

    items: tuple[RequirementCheckItem, ...] = field(default_factory=tuple)
    requires_human_review: bool = True


class RequirementValidator(Protocol):
    """Contract for validating extracted candidate data against vacancy criteria."""

    def validate(
        self,
        vacancy_requirements: dict[str, object],
        candidate_profile: dict[str, object],
    ) -> RequirementValidationReport:
        """Evaluate vacancy criteria and return human-reviewable evidence items."""
        ...
