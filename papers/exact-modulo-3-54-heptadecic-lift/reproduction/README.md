# MOD58149737003040059690390169-HEPTADECIC

Exact modulo $3^{54}$ heptadecic lift of the formal generating series $y(\sigma) = (1 + \sigma/2 + 54\,Q(\sigma))^{1/2}$, defined via the explicit quartic Hensel factorization in Section 1, opening the two-level pure-heptadecic window $3^{54}$--$3^{55}$.

## Contents
- `paper/main.tex`: LaTeX manuscript (A4, 11pt, `lmodern`, Version 1.0.1).
- `paper/main.pdf`: Compiled PDF manuscript (5 pages A4, 354,957 bytes).
- `paper/generate_fig.py`: Vector PDF figure generator.
- `paper/fig1_heptadecic_3p54.pdf`: Two-panel figure (ablation split and $Q_3^{17} \bmod 3$ support).
- `verification/verify_mod58149737003040059690390169_heptadecic.py`: Read-only pure-stdlib Python verifier (82 checks, zero floats, dual-mode deterministic).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Running the verifier
Typical runtime is approximately 20--60 seconds per run depending on CPU load (dominated by the shifted-factorial block loop).

```bash
python3 -I -B verification/verify_mod58149737003040059690390169_heptadecic.py
python3 -I -B -O verification/verify_mod58149737003040059690390169_heptadecic.py
python3 -I -B verification/verify_mod58149737003040059690390169_heptadecic.py --mutate 1
python3 -I -B verification/verify_mod58149737003040059690390169_heptadecic.py --mutate 2
python3 -I -B verification/verify_mod58149737003040059690390169_heptadecic.py --mutate 3
python3 -I -B verification/verify_mod58149737003040059690390169_heptadecic.py --negative
```

Concept DOI: https://doi.org/10.5281/zenodo.25542478  
Prior version (v1.0.0): https://doi.org/10.5281/zenodo.25542479

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612739
