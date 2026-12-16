# Reproducibility verification

Date: 2026-12-16
Platform: Microsoft Windows
Reference commit: 6d46af18821ba9accc234f2e71f30ef454efec69

## Integrity verification

CHECKED=16 ERRORS=0

## Statistical reproduction

C00 192 132
C01 192 132
C02 192 187
C03 192 132
C04 192 192
C05 192 192
C06 192 192

Paired transition matrix:
[[129, 3],
 [58, 2]]

Accuracy gain: 0.2864583333333333
95% context bootstrap CI: [0.22395833, 0.34895833]

NumPy: 2.5.5
Matplotlib: 3.11.2

## Verdict

PASS_STATISTICAL_REPRODUCIBILITY

All 16 reference artifact checksums matched.
All seven condition counts and the reported paired
bootstrap result were reproduced from derived case data.

This verification does not reproduce the original
LLM inference, training, or distributed runtime.
