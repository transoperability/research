# MOD30903154382632612361920641803529-HENICOSIC

Exact $3$-adic henicosic closure of the normalized quartic Hensel root modulo $3^{66} = 30903154382632612361920641803529$ (second level of the henicosic window $m = 21$, precision $3^{66-64} = 9$), using $B = 3^{14} = 4782969$ (sanity-checked at $k \in \{70, 85, 119\}$).

## Author
Henry Chan Jung  
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (Version 1.0.1, A4)
- `paper/main.pdf` — compiled PDF manuscript
- `paper/fig1_henicosic_3p66.pdf` — Figure 1 (`Q_9(sigma)^21 mod 9` bipartite support)
- `paper/generate_fig.py` — Figure 1 generator script
- `verification/verify_mod30903154382632612361920641803529_henicosic.py` — read-only exact rational verifier (67 checks full / 48 checks `--core`, pure stdlib)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification & Runtime
- Fast core check (< 2 seconds):
```bash
python3 -I -B verification/verify_mod30903154382632612361920641803529_henicosic.py --core
```
Expected: `passed=48 failed=0 mode=core` (exit `0`).
- Full check (approximately 2--10 minutes depending on CPU load; dominated by the shifted-factorial remainder loop for $n \sim 3^{65}$):
```bash
python3 -I -B verification/verify_mod30903154382632612361920641803529_henicosic.py
```
Expected: `passed=67 failed=0` (exit `0`).
- Negative controls (core mode, exit `1`): `--mutate 1`, `--mutate 2`, `--mutate 3`, `--negative`.

Concept DOI: https://doi.org/10.5281/zenodo.25541140  
Prior version (v1.0.0): https://doi.org/10.5281/zenodo.25541141

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25614195
