"""Configuration placeholders for local embedding and NLP models.

Model weights are intentionally NOT downloaded during Phase 01.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class EmbeddingModelSpec:
    """Metadata and runtime specification for a local embedding model."""

    model_id: str
    role: str
    embedding_dimension: int
    license_name: str
    estimated_ram_mb: int
    normalize_embeddings: bool = True


PRIMARY_CANDIDATE_MODEL = EmbeddingModelSpec(
    model_id="BAAI/bge-base-en-v1.5",
    role="candidate_primary",
    embedding_dimension=768,
    license_name="MIT",
    estimated_ram_mb=1200,
)

BASELINE_COMPARISON_MODEL = EmbeddingModelSpec(
    model_id="sentence-transformers/all-MiniLM-L6-v2",
    role="baseline_comparison",
    embedding_dimension=384,
    license_name="Apache-2.0",
    estimated_ram_mb=450,
)


@dataclass(frozen=True, slots=True)
class AIModelConfig:
    """Central configuration for local AI execution."""

    primary_model: EmbeddingModelSpec = PRIMARY_CANDIDATE_MODEL
    baseline_model: EmbeddingModelSpec = BASELINE_COMPARISON_MODEL
    spacy_model_name: str = "en_core_web_sm"
    device: str = os.getenv("AI_DEVICE", "cpu")
    cache_dir: Path = Path(os.getenv("AI_MODEL_CACHE_DIR", "ai-engine/.cache"))
    allow_remote_api: bool = False
    offline_only: bool = True


DEFAULT_MODEL_CONFIG = AIModelConfig()
