# All-degree jump-energy identities, three-mode variance defects, and minimal-state rate obstructions for reversible Markov chains

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326  
Version: 1.0.0 (December 2026) · `doi:10.5281/zenodo.25552195`

Requires Python >= 3.9 (standard library only; no third-party packages required for replay).

- `paper/main.pdf` — the paper (version 1.0.0, December 2026).
- `paper/main.tex` — LaTeX source.
- `CITATION.cff` — citation metadata (version 1.0.0).
- `CHANGELOG.md` — release changelog.
- `RUN_RECORD.md` — clean-room replay record.
- `SHA256SUMS.txt` — SHA-256 manifest for all archived files (excluding itself).
- `verification/verify_multimode_reversible_chains.py` — exact pure-rational verifier covering Theorems 1–4 and Proposition 5 (supports `--negative`, exiting `2`).
- `verification/MultimodeReversibleChains.lean` — standalone Lean 4 (`Init`-only) formalization of unconditional all-`m >= 2` positivity `C_{m,r} > 0`, symbolic edgewise identities (`m = 2, 3, 4`), and minimal-state rate obstructions.

## Replay

Run from this folder:

- `sha256sum -c SHA256SUMS.txt`
- `python3 -I -S -B -W error verification/verify_multimode_reversible_chains.py`
- `python3 -O -I -S -B -W error verification/verify_multimode_reversible_chains.py`
- `python3 -I -S -B -W error verification/verify_multimode_reversible_chains.py --negative` (expected exit code `2`)
- `lean -DwarningAsError=true verification/MultimodeReversibleChains.lean` (requires Lean 4.35)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552195
