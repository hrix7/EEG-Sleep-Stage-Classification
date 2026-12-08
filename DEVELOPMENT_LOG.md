# Development log

## December 8, 2026
Implemented the original CPU-only synthetic starter and evidence gates. Tests and deterministic artifact verification must pass before initial commit/push. No public biomedical data acquired, no clinical validity or real-data performance claimed.

Initial Linux hosted run48191237365 passed all nine tests but failed byte verification of results.json. Added explicit 12-decimal artifact serialization for platform-level last-bit differences; full internal calculations and numerical tests retained, plus independent serialization tests. Regenerated artifacts and reran all tests before publishing the fix.
