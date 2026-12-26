# Chain-termination rigidity and weighted Tanaka prolongation for asymmetric two-chain rational-curve bracket tables (1.0.3)

Pure-rational verification and manuscript archive for the asymmetric two-chain `(a1, a2, 0)` follow-up to the rational-curve bracket baseline (`doi:10.5281/zenodo.25066510`, v1.0.1 `doi:10.5281/zenodo.25079032`).

- Concept DOI: `doi:10.5281/zenodo.25289582`
- Previous version (v1.0.2): `doi:10.5281/zenodo.25548210`
- Prior version (v1.0.1): `doi:10.5281/zenodo.25321290`

This 1.0.3 revision addresses findings from post-release review (see `CHANGELOG.md`).

## Contents

- `paper/main.tex`: LaTeX manuscript (US Letter)
- `paper/main.pdf`: Compiled PDF
- `verification/verify_asymmetric_chains.py`: Pure-rational Python verifier (28 asymmetric test cases, zero floats, zero asserts, dual-mode invariant; retained byte-identical from v1.0.2)
- `CHANGELOG.md`: Summary of changes in 1.0.3
- `CITATION.cff`: Citation metadata
- `SHA256SUMS`: SHA-256 manifest

## Replay

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_asymmetric_chains.py
python3 -I -O verification/verify_asymmetric_chains.py
```

Note: `verification/verify_asymmetric_chains.py` does not parse command-line arguments; flags such as `--negative` are ignored and produce the same exit-0 output token. Its `self_even_fail=5` count tests failure of the standard candidate completion on those five even-length tables rather than an exhaustive proof of non-existence.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25602048
