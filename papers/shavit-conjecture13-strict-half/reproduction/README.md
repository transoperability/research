# The Strict Half of Shavit's Conjecture 13 at All Rational Weights

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.2` (supersedes Version 1.0.1, `doi:10.5281/zenodo.25555487`)  
**Concept DOI:** `10.5281/zenodo.25554891`  
**License:** CC-BY-4.0

## Overview

This release package contains the manuscript, LaTeX source, exact-rational Python verifier, and companion pure-`Init` Lean 4 formalization proving the strict half of Conjecture 13 in Adam Y. Shavit, *Sharp stability constants of the weighted mean equation on an interval* (`arXiv:2612.31835v1` [math.FA; q-bio.NC], 19 Dec 2026, Appendix H) at all rational weights $t \in (0, 1/2)$, together with the exact irrational exception family $\{t_m^\ast\}_{m \ge 1}$ solving $P_m(t) = (1-t)t^m + 2t - 1 = 0$.

## Contents

- `paper/shavit-conjecture13-strict-half-1.0.2.pdf` — Compiled manuscript (8 pp., A4, 459,728 bytes, zero warnings).
- `paper/main.tex` — Self-contained LaTeX source (Version 1.0.2).
- `verification/verify_shavit_conjecture13.py` — Pure standard-library Python 3.9+ exact-rational verifier (`fractions.Fraction` and exact $\mathbb{Z}[(1+\sqrt{5})/2]$ arithmetic; zero floats, zero `assert` statements; unchanged from Version 1.0.1).
- `verification/ShavitConjecture13.lean` — Companion pure-`Init` Lean 4 formalization (zero Mathlib, zero `sorry`, zero `native_decide`; unchanged from Version 1.0.1).
- `CITATION.cff` — Citation metadata (Concept DOI `10.5281/zenodo.25554891`).
- `CHANGELOG.md` — Version history.
- `RUN_RECORD.md` — Exact build and verification record.
- `SHA256SUMS.txt` — SHA-256 checksums for all package files.

## Reproducing the Verification

```bash
python3 -I -S -B -W error verification/verify_shavit_conjecture13.py
python3 -O -I -S -B -W error verification/verify_shavit_conjecture13.py
python3 -I -S -B -W error verification/verify_shavit_conjecture13.py --negative
sha256sum -c SHA256SUMS.txt
```

Expected stdout (exit code `0`, empty stderr, byte-identical across both modes):

```text
SHAVIT_CONJ13_VERIFIER_PASS weights=197 sym=142 pairs=339 sep=142 mod=6176 brackets=7(0.3819660112..0.4980912151)
```

Expected `--negative` stdout (exit code `2`, empty stderr):

```text
NEGATIVE_REJECTED: P_1((3-sqrt(5))/2) = 0 in Z[(1+sqrt(5))/2], forcing R_C(1/2) = R_B(1/2) = 1/2
```

Paper and reproduction archive (Concept DOI): https://doi.org/10.5281/zenodo.25554891

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649158
