# Verified synthetic starter benchmark

Five synthetic oscillation classes with training-only standardized spectral centroids. Two-second fixtures are NOT scored sleep stages.

Original synthetic fixtures only; no clinical performance.

```json
{
  "model": {
    "centers": [
      [
        1.996354431831,
        -0.491851815399,
        -0.489349124519,
        -0.511207559622,
        -0.539789157645
      ],
      [
        -0.479557835459,
        1.993980303226,
        -0.508517142838,
        -0.481627514685,
        -0.489651683172
      ],
      [
        -0.50260731092,
        -0.521884063517,
        1.996207970967,
        -0.517489306186,
        -0.506251450387
      ],
      [
        -0.527011815682,
        -0.484402105221,
        -0.534107619406,
        1.994034535901,
        -0.457123264826
      ],
      [
        -0.48717746977,
        -0.495842319088,
        -0.464234084203,
        -0.483710155408,
        1.99281555603
      ]
    ],
    "fit_split": "train",
    "mean": [
      0.169871666662,
      0.178699233477,
      0.183630043314,
      0.181946795478,
      0.285852261069
    ],
    "sd": [
      0.280143389903,
      0.272465519207,
      0.282013536434,
      0.277511016742,
      0.269334848382
    ]
  },
  "test": {
    "accuracy": 1.0,
    "cohens_kappa": 1.0,
    "confusion_rows_true": [
      [
        3,
        0,
        0,
        0,
        0
      ],
      [
        0,
        3,
        0,
        0,
        0
      ],
      [
        0,
        0,
        3,
        0,
        0
      ],
      [
        0,
        0,
        0,
        3,
        0
      ],
      [
        0,
        0,
        0,
        0,
        3
      ]
    ],
    "macro_f1_defined_classes": 1.0,
    "per_class_f1": [
      1.0,
      1.0,
      1.0,
      1.0,
      1.0
    ],
    "predictions": [
      0,
      1,
      2,
      3,
      4,
      0,
      1,
      2,
      3,
      4,
      0,
      1,
      2,
      3,
      4
    ],
    "quadratic_weighted_kappa": 1.0,
    "support": 15
  },
  "validation": {
    "accuracy": 1.0,
    "cohens_kappa": 1.0,
    "confusion_rows_true": [
      [
        3,
        0,
        0,
        0,
        0
      ],
      [
        0,
        3,
        0,
        0,
        0
      ],
      [
        0,
        0,
        3,
        0,
        0
      ],
      [
        0,
        0,
        0,
        3,
        0
      ],
      [
        0,
        0,
        0,
        0,
        3
      ]
    ],
    "macro_f1_defined_classes": 1.0,
    "per_class_f1": [
      1.0,
      1.0,
      1.0,
      1.0,
      1.0
    ],
    "predictions": [
      0,
      1,
      2,
      3,
      4,
      0,
      1,
      2,
      3,
      4,
      0,
      1,
      2,
      3,
      4
    ],
    "quadratic_weighted_kappa": 1.0,
    "support": 15
  }
}
```

Split audit: {"records": 75, "groups": 15, "split_records": {"train": 45, "validation": 15, "test": 15}, "duplicate_payloads": 0, "group_overlap": 0}
Data SHA256: c52c5570a0f410eccff4157d7c95d0843bea3825c8e43c07ca7820f30f1ba9be
