"""Semantic matching interface between vacancies and candidate profiles."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True, slots=True)
class SemanticMatchReport:
    """Explainable similarity metrics to support human HR review.

    This output assists recruiters and never automatically rejects or hires.
    """

    model_id: str
    overall_similarity: float
    section_similarities: dict[str, float] = field(default_factory=dict)
    matched_evidence: tuple[str, ...] = field(default_factory=tuple)


class SemanticMatcher(Protocol):
    """Contract for computing explainable semantic alignment scores."""

    def match(
        self,
        vacancy_vector: tuple[float, ...],
        candidate_vector: tuple[float, ...],
    ) -> SemanticMatchReport:
        """Compare vacancy and candidate vectors and return similarity metrics."""
        ...
