"""Smoke tests for Phase 01 AI engine interface scaffolding."""

import sys
from pathlib import Path

AI_ENGINE_ROOT = Path(__file__).resolve().parent.parent / "ai-engine"
if str(AI_ENGINE_ROOT) not in sys.path:
    sys.path.insert(0, str(AI_ENGINE_ROOT))

from ai_engine.config import DEFAULT_MODEL_CONFIG  # noqa: E402
from ai_engine.requirement_validation import RequirementValidationReport  # noqa: E402


def test_ai_engine_offline_defaults() -> None:
    """Ensure local-only AI defaults disallow paid remote APIs."""
    assert DEFAULT_MODEL_CONFIG.allow_remote_api is False
    assert DEFAULT_MODEL_CONFIG.offline_only is True
    assert DEFAULT_MODEL_CONFIG.primary_model.model_id == "BAAI/bge-base-en-v1.5"
    assert DEFAULT_MODEL_CONFIG.baseline_model.model_id == "sentence-transformers/all-MiniLM-L6-v2"


def test_requirement_validation_requires_human_review() -> None:
    """Ensure decision-support validation defaults to human review."""
    report = RequirementValidationReport()
    assert report.requires_human_review is True
