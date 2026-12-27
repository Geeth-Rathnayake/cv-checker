# AI Engine (Local NLP & Semantic Matching)

Independent Python module responsible for local CV document parsing, structured feature extraction, embedding generation, and explainable candidate-to-vacancy matching.

## Design Principles

- **100% Local Execution:** Runs on CPU (`torch` CPU edition + `sentence-transformers` + `spaCy`). No paid external AI APIs or cloud CV processing.
- **Decision Support Only:** Produces transparent similarity metrics, extracted evidence, and requirement checks for human HR reviewers. Never auto-rejects or auto-hires.
- **Deferred Model Weights:** Phase 01 establishes clean interfaces and configuration placeholders (`BAAI/bge-base-en-v1.5` and `sentence-transformers/all-MiniLM-L6-v2`) without downloading large weight files yet.

See [docs/AI_MODEL_PLAN.md](../docs/AI_MODEL_PLAN.md) for model licensing, compatibility, RAM requirements, and weight download procedures.
