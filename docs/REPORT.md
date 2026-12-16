# PAPER01 AUDIT v1.0 — LATENT05B

Scope: independent recalculation from archived receipts, not independent model execution. All 47 manifest hashes verified. Source: PAPER01_RUNTIME_EVIDENCE_20261216T141404Z.tar.gz (SHA-256 in results.json).

192 paired cases, 48 contexts of four cases, seven conditions, 1,344 records. Each condition covers exactly the gold IDs; duplicate pairs rejected. Correctness is final decision == gold target. All seven accuracy counts match LOCAL_REPLAY.json.

C00: 132/192 (68.75%); C02: 187/192 (97.40%); C06: 192/192 (100%, structured fallback). C00→C02: 129 preserved, 3 degraded, 58 repaired, 2 still wrong. Net gain 55/192 = 28.65 percentage points. Paired context bootstrap (100,000 draws, NumPy seed 42, percentile interval): 22.40–34.90 percentage points. This interval assumes contexts are exchangeable; no generalization across models or tasks is established.

C02: 169 certified closures, zero observed false closures. Mean payload 76.03 vs 64 B; mean request+ACK bytes 5497.53 vs 1142.66 B. These are recorded application-level bytes, not packet capture or total network overhead. Remote RTT values are imported from the separate live summary, not recalculated here. Local RTT is summed per case from recorded events.

F2 live verification reports 192/192 decision agreement and 132/192 correct, separately from archived-vector correction. No new LLM execution performed. No independent bibliography verification or full LATENT04–06 audit performed. The three figures are derived from the CSV tables; English labels chosen for future publication.

## Reproduction
Python 3.10+; numpy, matplotlib. Run:
`python analyze.py /path/to/PAPER01_RUNTIME_EVIDENCE_20261216T141404Z.tar.gz ./reproduced`

Outputs: cases.csv, metrics.csv, results.json, accuracy/transitions/cost in PNG and SVG. Original source archive is not duplicated in this package. No secret keys are included.
