"""Local text embedding service interface."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, Sequence

from ai_engine.config import EmbeddingModelSpec


@dataclass(frozen=True, slots=True)
class EmbeddingVector:
    """Dense vector output produced by a local embedding model."""

    model_id: str
    dimension: int
    values: tuple[float, ...]


class EmbeddingService(Protocol):
    """Contract for generating vector embeddings strictly on local hardware."""

    @property
    def model_spec(self) -> EmbeddingModelSpec:
        """Return metadata for the configured local embedding model."""
        ...

    def embed_texts(self, texts: Sequence[str]) -> list[EmbeddingVector]:
        """Generate normalized dense vectors for the given input strings."""
        ...
