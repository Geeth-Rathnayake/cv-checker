# AI Model Plan (Local CPU NLP & Embeddings)

## Principles

- **100% Local Execution:** No OpenAI, Anthropic, Gemini, or cloud CV parsing APIs.
- **Human Decision Support:** AI produces similarity scores, matched skill evidence, and requirement checks for HR review. Automated rejection or hiring is disallowed.
- **Phase 01 Scope:** Clean Python interfaces and model configuration placeholders only. Model weights are **not** downloaded in Phase 01.

## Selected Models

| Role | Model ID | Dimension | License | Approx. Download | Est. Inference RAM | PyTorch Compatibility |
|------|----------|-----------|---------|------------------|--------------------|-----------------------|
| Primary Candidate | `BAAI/bge-base-en-v1.5` | 768 | MIT | ~438 MB | ~1.2 GB | PyTorch >= 2.2 (CPU), `sentence-transformers` >= 3.0 |
| Baseline Comparison | `sentence-transformers/all-MiniLM-L6-v2` | 384 | Apache-2.0 | ~90 MB | ~450 MB | PyTorch >= 2.2 (CPU), `sentence-transformers` >= 3.0 |
| NLP Linguistic Pipeline | `en_core_web_sm` (spaCy) | N/A | MIT | ~12 MB | ~150 MB | `spaCy` >= 3.7 (Note: verify Python 3.12 wheel support) |

## Hardware Fit Assessment

- **Workstation RAM:** ~16 GB physical RAM (~6.8 GB available during typical desktop usage) is sufficient for sequential CPU inference with either model (`~1.2 GB` peak for `bge-base-en-v1.5`).
- **Disk Space Caution:** `C:` drive currently has limited free space (`~7.3 GB`). Store downloaded Hugging Face caches (`AI_MODEL_CACHE_DIR`) on a drive with ample free space (e.g., `H:`) or clean `C:` before downloading weights in the AI phase.

## Future Model Download Procedure (Post-Phase 01)

1. Activate the `ai-engine` Python 3.12 virtual environment.
2. Configure `HF_HOME` / `AI_MODEL_CACHE_DIR` to the target local cache path.
3. Run an explicit offline-caching script:
   ```python
   from sentence_transformers import SentenceTransformer

   SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
   SentenceTransformer("BAAI/bge-base-en-v1.5")
   ```
4. For spaCy: `python -m spacy download en_core_web_sm`.
5. Once cached locally, set `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` in runtime environments so no outbound calls occur during CV screening.
