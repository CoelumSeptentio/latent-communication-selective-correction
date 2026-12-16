# Latent communication with selective correction

Research artifact by Erlendas Meškys. Preliminary LATENT05B pilot study.

## Results
192 paired cases, 48 contexts, seven conditions. C00: 132/192; C02: 187/192; C06: 192/192 with structured fallback. Context bootstrap gain: 28.65 percentage points (95% interval 22.40–34.90).

## Reproduce
Python 3.10+; `pip install -r requirements.txt`. Run `python src/analyze.py /path/to/PAPER01_RUNTIME_EVIDENCE_20261216T141404Z.tar.gz reproduced` with the original archive, not included pending disclosure review. For a standalone recalculation from derived case data, run `python src/recheck.py`.

See docs/REPORT.md for scope and limitations. Archived-vector analysis is not a new LLM run. No claim of generalization.

## Availability and rights
Private review draft. Original runtime archive, model weights, and experimental implementation are not included. License and public release pending author/institution approval.

## Licensing

- Software: MIT License.
- Original research data, results and documentation: CC BY 4.0.
- Copyright (c) 2026 Erlendas Meškys.

See LICENSE.md for licensing scope and third-party exclusions.
