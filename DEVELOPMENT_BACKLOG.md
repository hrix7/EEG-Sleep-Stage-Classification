# Ordered development backlog

1. Verify Sleep-EDF Expanded 1.0.0 terms/version/checksums and subject/slide/eye/study mapping; implement local adapter with independent integrity fixtures.
2. Add realistic nuisance/shift scenarios and independent baseline comparisons without tuning on test labels.
3. Add appropriate uncertainty and failure analysis after sample/group semantics are established.
4. Consider larger models only after reproducible real-data baseline and compute review.

Completed December 8: original modality-specific synthetic baseline, grouped splits, leak/hash checks, measured deterministic reports, tests, read-only daily workflow. Do not repeat starter creation as new work.

## December 9 — Reject invalid training domains
Centroid fitting now rejects bool/float/string/out-of-range class labels before extracting features, instead of silently allowing aliases or including unmodelled classes in normalization. Class count and nonnumeric/bool feature values also fail explicitly. Independent hand-centroid and holdout-independence fixtures retain valid model behavior. No generated cohort, parameters or feature definitions changed. Next: apply reviewed integrity contracts to dataset-specific adapters; no real-data training claim.

## December 14 — Prediction numerical integrity
Reject malformed model normalization/centers and boolean, nonnumeric or nonfinite features before inference. Euclidean distance avoids squared-distance overflow choosing a false first-class tie; nonrepresentable standardized features/distances fail explicitly. Independent hand-centroid/tie, large-finite-distance, malformed-model and overflow fixtures added. Valid synthetic cohorts and evaluation remain unchanged; no real sleep-stage or clinical result. Next: review analogous inference helpers in ECG/histology/retinal starters, then verified release-specific adapters.
