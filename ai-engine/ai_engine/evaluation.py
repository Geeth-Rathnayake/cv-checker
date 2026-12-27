"""Offline model evaluation and benchmark comparison interfaces."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True, slots=True)
class ModelBenchmarkResult:
    """Evaluation metrics comparing baseline and candidate embedding models."""

    model_id: str
    dataset_name: str
    metrics: dict[str, float] = field(default_factory=dict)
    average_latency_ms: float = 0.0


class Evaluator(Protocol):
    """Contract for benchmarking local models on synthetic or anonymized test sets."""

    def evaluate(self, model_id: str, dataset_name: str) -> ModelBenchmarkResult:
        """Compute retrieval and ranking quality metrics for a local model."""
        ...
