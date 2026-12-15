# Development log

## December 8, 2026
Implemented the original CPU-only synthetic starter and evidence gates. Tests and deterministic artifact verification must pass before initial commit/push. No public biomedical data acquired, no clinical validity or real-data performance claimed.

Initial Linux hosted run48191237365 passed all nine tests but failed byte verification of results.json. Added explicit 12-decimal artifact serialization for platform-level last-bit differences; full internal calculations and numerical tests retained, plus independent serialization tests. Regenerated artifacts and reran all tests before publishing the fix.

## December 9 — Reject invalid training domains
Centroid fitting now rejects bool/float/string/out-of-range class labels before extracting features, instead of silently allowing aliases or including unmodelled classes in normalization. Class count and nonnumeric/bool feature values also fail explicitly. Independent hand-centroid and holdout-independence fixtures retain valid model behavior. No generated cohort, parameters or feature definitions changed. Next: apply reviewed integrity contracts to dataset-specific adapters; no real-data training claim.

## December 14 — Prediction numerical integrity
Reject malformed model normalization/centers and boolean, nonnumeric or nonfinite features before inference. Euclidean distance avoids squared-distance overflow choosing a false first-class tie; nonrepresentable standardized features/distances fail explicitly. Independent hand-centroid/tie, large-finite-distance, malformed-model and overflow fixtures added. Valid synthetic cohorts and evaluation remain unchanged; no real sleep-stage or clinical result. Next: review analogous inference helpers in ECG/histology/retinal starters, then verified release-specific adapters.
