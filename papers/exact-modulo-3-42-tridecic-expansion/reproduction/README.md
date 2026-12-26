# MOD109418989131512359209-TRIDECIC

Exact modulo-$3^{42}$ tridecic expansion of the Hensel branch series: closing the pure-tridecic window (version 1.0.2).

## Author
Henry Chan Jung
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (4 pages, A4)
- `paper/main.pdf` — compiled PDF manuscript
- `paper/fig_tridecic_3p42.pdf` — Figure 1 (pure-tridecic mismatch refill & $Q_{27}(\sigma)^{13} \bmod 27$ support)
- `generate_fig.py` — Figure 1 generator script (`pathlib`-based, no hardcoded paths)
- `verification/verify_mod109418989131512359209_tridecic.py` — read-only exact verifier (pure stdlib: `fractions`, `math`, `sys`; 80 checks including 4 quartic residuals, $\rho^2 \equiv R$, and $(4S-P)^2 \equiv 4R$; strict CLI controls)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
Full suite (80 checks, ~5 s):
```bash
python3 -I -B verification/verify_mod109418989131512359209_tridecic.py
```
Expected: `passed=80 failed=0` (exit code `0`, byte-identical with `-I -B -O`).
Single-mutation negative controls (exit code `1`): `--mutate {1,2,3}` (alias `--negative {1,2,3}`). Any invalid argument prints usage to `stderr` and exits `2`.

Zenodo record: https://doi.org/10.5281/zenodo.25539039 (concept DOI: https://doi.org/10.5281/zenodo.25440216, previous v1.0.0: https://doi.org/10.5281/zenodo.25440217)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25626265
