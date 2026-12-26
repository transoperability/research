# Exact Transport and the Sharp Single-Probe Condition Number on Fixed-Moment Fibers

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `paper/Jung_2026_exact-transport-sharp-single-probe.pdf` — compiled manuscript (7 pages)
- `paper/main.tex` — LaTeX source
- `verification/verify_fiber_transport.py` — baseline pure Python 3 stdlib verification (Theorems 1–3, Corollary 1)
- `verification/verify_optimal_probe.py` — companion pure Python 3 stdlib verification (Corollary 2: optimal single probe on [1, 4])
- `SHA256SUMS` — SHA-256 checksums for all files

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_fiber_transport.py
python3 -I -B -O verification/verify_fiber_transport.py
python3 -I -B verification/verify_optimal_probe.py
python3 -I -B -O verification/verify_optimal_probe.py
```

Expected outputs:
```text
FIBER_TRANSPORT_PASS pairs=1632 probes=8160 below_2s=991 sharp=11881/432 transfer=2 parity_grids=3
OPTIMAL_PROBE_RC2_PASS rational=150 high_prec=152 c0=0.7320508076 c_star=0.9067177515 L_min=224.4931762441
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141050
