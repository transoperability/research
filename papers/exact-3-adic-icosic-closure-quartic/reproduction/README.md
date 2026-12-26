# MOD3433683820292512484657849089281-ICOSIC

Exact 3-adic icosic closure of the normalized quartic Hensel root modulo $3^{64} = 3433683820292512484657849089281$ (final level of the icosic window $m = 20$, mod $27$).

## Author
Henry Chan Jung
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (Version 1.0.1, A4)
- `paper/main.pdf` — compiled PDF manuscript
- `paper/fig1_icosic_3p64.pdf` — Figure 1 (`Q_27(sigma)^20 mod 27` support)
- `paper/generate_fig.py` — Figure 1 generator script
- `verification/verify_mod3433683820292512484657849089281_icosic.py` — read-only exact rational verifier (`80/80` checks, pure stdlib, exact degree-9 sub-block optimization at `b = 3^7`, strict `--negative` / `--mutate {1,2,3}` / `--skip-b` CLI)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
Full deterministic replay (~2.1 s):
```bash
python3 -I -B verification/verify_mod3433683820292512484657849089281_icosic.py
```
Expected: `passed=80 failed=0` (exit code `0`; identical under `-O`).

Fast prefix replay (skips `B = 3^13` and tower):
```bash
python3 -I -B verification/verify_mod3433683820292512484657849089281_icosic.py --skip-b
```
Expected: `passed=60 failed=0 SKIPPED_B=1` (exit code `0`).

Mutation checks (all exit `1`; unknown args exit `2`):
```bash
python3 -I -B verification/verify_mod3433683820292512484657849089281_icosic.py --negative
python3 -I -B verification/verify_mod3433683820292512484657849089281_icosic.py --mutate 2
python3 -I -B verification/verify_mod3433683820292512484657849089281_icosic.py --mutate 3
```

Prior released version: https://doi.org/10.5281/zenodo.25541205 · Concept DOI: https://doi.org/10.5281/zenodo.25541204

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615578
