# Verified synthetic starter benchmark

Five synthetic oscillation classes with training-only standardized spectral centroids. Two-second fixtures are NOT scored sleep stages.

Original synthetic fixtures only; no clinical performance.

```json
{
  "model": {
    "mean": [
      0.16987166666243786,
      0.17869923347676486,
      0.18363004331377186,
      0.18194679547762624,
      0.2858522610693992
    ],
    "sd": [
      0.2801433899032204,
      0.27246551920729256,
      0.28201353643355326,
      0.2775110167421534,
      0.2693348483818042
    ],
    "centers": [
      [
        1.996354431831115,
        -0.4918518153994993,
        -0.48934912451940105,
        -0.5112075596215652,
        -0.5397891576447
      ],
      [
        -0.47955783545875896,
        1.993980303225568,
        -0.508517142838402,
        -0.48162751468541565,
        -0.48965168317231744
      ],
      [
        -0.5026073109203056,
        -0.5218840635169586,
        1.9962079709672997,
        -0.5174893061858199,
        -0.5062514503868156
      ],
      [
        -0.5270118156820537,
        -0.4844021052207452,
        -0.5341076194064917,
        1.99403453590127,
        -0.45712326482598087
      ],
      [
        -0.4871774697699967,
        -0.4958423190883653,
        -0.46423408420300544,
        -0.4837101554084695,
        1.9928155560298144
      ]
    ],
    "fit_split": "train"
  },
  "validation": {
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
    "accuracy": 1.0,
    "macro_f1_defined_classes": 1.0,
    "per_class_f1": [
      1.0,
      1.0,
      1.0,
      1.0,
      1.0
    ],
    "cohens_kappa": 1.0,
    "support": 15,
    "quadratic_weighted_kappa": 1.0,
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
    ]
  },
  "test": {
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
    "accuracy": 1.0,
    "macro_f1_defined_classes": 1.0,
    "per_class_f1": [
      1.0,
      1.0,
      1.0,
      1.0,
      1.0
    ],
    "cohens_kappa": 1.0,
    "support": 15,
    "quadratic_weighted_kappa": 1.0,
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
    ]
  }
}
```

Split audit: {"records": 75, "groups": 15, "split_records": {"train": 45, "validation": 15, "test": 15}, "duplicate_payloads": 0, "group_overlap": 0}
Data SHA256: c52c5570a0f410eccff4157d7c95d0843bea3825c8e43c07ca7820f30f1ba9be
