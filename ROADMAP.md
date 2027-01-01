# Digit reader engineering roadmap

[Application and setup](README.md)

## Current scope

The live digit pad sends 64 intensities to a logistic classifier trained on scikit-learn digits. Vercel reads immutable SQLite weights. The separate Streamlit application loads MNIST and EMNIST CNN checkpoints.

The phases below are planned. Each exit check must pass before the next phase. Performance thresholds are proposed release criteria.

## Phase 1 · Immediate hardening and technical debt

**Align drawing, training and scoring**

- [x] Check `client/app.js` against the 8 × 8 normalization in `train_demo.py`. Cover blank input, a single stroke, edge strokes, a cleared pad and rapid redraws. Cancel stale predictions when the canvas changes.
- [x] Validate ten weight rows of length 64 and ten finite biases before packaging. `service.py` uses paired iteration over weights and inputs, so an incomplete row could silently shorten the computation.

**Exit check** — Exercise both self-hosted and packaged `/api/predict` routes. Reject blank or malformed features, verify the held-out seven and match the reference top class for a frozen set spanning all ten digits.

**Phase 1 verification** — Validated digit model dimensions and preprocessing and protected drawing results from stale input. Source and packaged contracts, API smoke tests and live Chrome.

## Phase 2 · Production infrastructure and CI/CD

**Exercise both storage modes**

- [x] Convert `Dockerfile.service` to a multi-stage build with a wheel builder and a non-root runtime. Use Docker Compose profiles for the mounted activity volume and the immutable output of `prepare_release.py`.
- [x] In GitHub Actions run Ruff, `python test_service.py` with HTTPX installed and a headless drawing test. Replace source-string substitutions in `prepare_release.py` with a tested storage adapter so release generation fails on incompatible schemas.

**Exit check** — Deploy the generated directory to Vercel preview. Verify health, a known digit and no database writes. Revert the complete release if the client and model disagree. Keep the writable Docker volume out of Vercel.

**Phase 2 delivery** — See [container release](README.md#container-release) for reproducible checks, deployment gates and rollback.

## Phase 3 · Observability and benchmarking

**Benchmark handwriting separately from training data**

- [ ] Log structured route, status, duration and model version. Separate empty-drawing rejection from inference failures. Never record raw images, pixel arrays or individual predictions.
- [ ] Run the seeded held-out test in `train_demo.py` and an independent, permissioned set of actual canvas drawings. Report per-digit confusion, macro F1 and p95 response time for each release.

**Exit check** — Maintain the current held-out accuracy gate above 90%. Report the gap between reference digits and drawn input, and require investigation for any new class-specific collapse.

## Phase 4 · Advanced feature expansion

**Introduce an explicit letter mode**

- [ ] Before exposing EMNIST, document the notebook export, verify orientation and label order against `src/predict.py`, and test the exact checkpoint expected by the Streamlit app.
- [ ] Design a mode selector with input dimensions and available labels declared by the chosen model. Keep letter mode disabled until its artifact and tests are present. Offer an opt-in correction mechanism that counts disagreements without keeping handwriting.

**Exit check** — Verify one known example per supported label and check that a missing letter checkpoint leaves the production digit route usable. Do not mix letter scores with the digit benchmark.
