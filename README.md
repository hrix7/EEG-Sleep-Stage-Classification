# EEG Sleep Stage Classification

A reproducible starter research pipeline, independently developed for the biomedical engineering portfolio. **Current stage: tested synthetic baseline and data-integrity foundation.** The project title describes the intended research direction, not an implemented clinical detector.

## Run locally

Python 3.11; no downloads, credentials, GPU or third-party packages required.

```sh
python3 -m unittest discover -s tests -v
python3 pipeline.py --verify
# After an intentional tested source change:
python3 pipeline.py
python3 pipeline.py --verify
```

`src/method.py` defines the modality-specific generator, features and evaluation. `src/common.py` audits group-disjoint train/validation/test records, rejects exact duplicate payloads and evaluates fixed baselines. Reports include source/config/data hashes; `--verify` recomputes all bytes and fails on tampering or stale artifacts. `results/preview.json` contains one synthetic test example; the complete fixture set is regenerated in memory and its hash is recorded. Results in `results/` are measured on original synthetic fixtures only. No metrics are manually filled in. See [current report](results/report.md) and [data provenance](docs/DATA_PROVENANCE.md).

Daily GitHub Actions use read-only permissions and pinned actions to test and verify the committed report before rebuilding. They never push code, download patient data or spend on compute. The separately configured daily coding schedule selects substantive source improvements, runs full tests before normal pushes, follows hosted CI and updates the existing portfolio with the exact verified snapshot.

## Next steps

See DEVELOPMENT_BACKLOG.md. Real-data adapters, CNN/Transformer training, uncertainty and clinically meaningful evaluation require a verified release and suitable resources. No clinical use or diagnostic validity.

Artifact floating-point values are serialized to 12 decimal places to avoid irrelevant platform-libm last-bit differences in DFT/normalization output. Model fitting, predictions and independent numerical tests retain full floating-point calculations; no scientific threshold or test tolerance was relaxed. Verification still requires exact artifact bytes at this documented display precision.

## December 14 — Prediction numerical integrity
Reject malformed model normalization/centers and boolean, nonnumeric or nonfinite features before inference. Euclidean distance avoids squared-distance overflow choosing a false first-class tie; nonrepresentable standardized features/distances fail explicitly. Independent hand-centroid/tie, large-finite-distance, malformed-model and overflow fixtures added. Valid synthetic cohorts and evaluation remain unchanged; no real sleep-stage or clinical result. Next: review analogous inference helpers in ECG/histology/retinal starters, then verified release-specific adapters.
