# Family Dependence of Unlabeled Test-Time Adaptation and Single-Marginal Ceilings in Domain Shattering

Version 1.0.2 (December 26, 2026)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Websites: https://www.transoperability.com/ | https://www.transoperability.org/
ORCID: 0009-0007-6512-3326

## Contents

- `domain-shattering-unlabeled-adaptation.pdf` — compiled manuscript (8 pages, A4)
- `domain-shattering-unlabeled-adaptation.tex` — LaTeX source
- `scripts/verify_dwork_2506_16704.py` — exact rational verifier (Python standard library, 50 checks, suites S1–S6)
- `scripts/verify_dwork_2506_16704.c` — matching C99 integer verifier (50 checks, byte-identical output)
- `scripts/check_independent_domain_shattering.py` — independent finite-distribution verifier (142 checks, exhaustive domain-shattering computation via exact integer bitmasks, ~0.10 s, 3 mutation tests)
- `scripts/dwork_2506_16704_domain_shattering_gaps.lean` — Lean 4 core integer-arithmetic lemmas (16 numbered theorems, 8 helper lemmas; integer arithmetic only)
- `logs/` — captured stdout logs from running the Python, C99, and independent verifiers
- `CHANGELOG.md` — release notes
- `RUN_RECORD.md` — verification and build record
- `SHA256SUMS` — SHA-256 checksums for all files in the package

## Scope Disclosures

- Suite S2 in `verify_dwork_2506_16704.py` / `.c` checks the closed-form lower-bound expression directly and is near-tautological.
- Suite S4 assumes the companions' baseline error is below `tau - alpha`.
- The Lean 4 file covers integer-arithmetic steps only (no probability distributions, domain shattering, or learners) and was not re-compiled in the build environment (no Lean 4 CLI installed).

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -B scripts/verify_dwork_2506_16704.py
python3 -I -B scripts/check_independent_domain_shattering.py
cc -std=c99 -O3 -Wall -Wextra -Werror -o /tmp/verify_dwork scripts/verify_dwork_2506_16704.c -lm && /tmp/verify_dwork
# Optional (requires Lean 4 CLI; core integer-arithmetic lemmas only):
# lean scripts/dwork_2506_16704_domain_shattering_gaps.lean
```

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25616459
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25631349

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643398
