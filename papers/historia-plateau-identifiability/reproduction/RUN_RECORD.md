# Verification of the input manuscript

The checks below were run on the 13 December 2026 submission. The publication build uses Tectonic and a fresh checksum list.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS |  | 15/15 OK; the file set equals the list |
| C1 verification/verify_sharp_residual_bound.py | PASS | 0.2 s | SHARP_BOUND_VERIFIED pairs_225=225 strictly_sharper_eta_pos=210 examples=[regime_M_ge_eta:720=720<1020,regime_M_lt_eta:588=588<1680] |
| C1 verification/PlateauIdentifiability.lean (baseline 4*n*eta*(M+eta)) | PASS (v1.0.1 baseline) | 0.7 s | 'eta_plateau_residual_bound' depends on axioms: [propext, Classical.choice, Quot.sound] |
| C2 verification/verify_historia_plateau_v1.py | PASS | 0.3 s | ALL_VERIFIED cells=36 runs_total=720 thera_free_n20_L0.5=60.0 hall_free_n20_L0.5=133.5 witness_chi2=[1.547, 3.675] |
| C2 verification/replay_plateau_binding_20261201.py | PASS | 0.2 s | PLATEAU_BINDING_PASS: 36 planned cells, 108 replayed medians, two shifted pairs and Lean literals |
| pdflatex main.tex (2-pass) | PASS |  | 0 warnings, 14 pages |
