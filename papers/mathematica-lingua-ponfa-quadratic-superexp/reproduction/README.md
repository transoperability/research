# For every s≥3, s+1 binary partially ordered automata with s states meet in a finite language of s^Θ(s) words

Version: `1.0.3` (based on published v1.0.2, `doi:10.5281/zenodo.25079402`; concept DOI `doi:10.5281/zenodo.25022757`)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/
Keywords: partially ordered automata, nondeterministic finite automata, intersection of regular languages, finite languages, language generation in the limit, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents

- `paper/main.pdf` — compiled manuscript (7 pages).
- `paper/main.tex` — LaTeX source.
- `verification/verify_ponfa_quadratic.py` — baseline exact integer/product-automaton verifier (preserved byte-for-byte from v1.0.2).
- `verification/verify_ponfa_upper_bound.py` — companion exact integer/Fraction verifier for the complementary upper bound $L(k,s) \le k(s-1)$, exact $L(2,s) = 2(s-1)$, strict ratio $\ell(s)/(s^2-1) < 3/4$, binary cardinality bounds, and boundary cases.
- `raw/RUN_PONFA_QUADRATIC.txt` — preserved baseline run record.
- `raw/THEOREM_PONFA_QUADRATIC.md` — preserved historical derivation. Its first argument in L_max(2,s) denotes alphabet size, whereas L(k,s) in the paper uses the number of factors. The paper gives the current statements and attribution.
- `witnesses/verification.log` — preserved baseline verification log.
- `witnesses/baseline.sha256` — baseline checksums, checked from the archive root.
- `SHA256SUMS` — complete bundle SHA-256 manifest.

## Replay

Run from the root of the unpacked archive (Python 3.9+, standard library only):

```bash
sha256sum -c SHA256SUMS
python3 -I -B -O verification/verify_ponfa_quadratic.py
python3 -I -B -O verification/verify_ponfa_upper_bound.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25171437
