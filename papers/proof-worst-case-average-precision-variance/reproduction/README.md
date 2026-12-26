# A Proof of the Worst-Case Average-Precision Variance Conjecture via a Quadratic Lyapunov Certificate

**Version:** 1.0.0 (2026-12-26)  
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Website:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Primary Reference:** Wenxin Jiang, *Statistical Views on Average Precision: Confidence Intervals and Test-Set Sizes*, `arXiv:2612.21154v1` (Conjecture 3.4, Theorem 3.3, Corollary 3.2, Corollary 3.6, Proposition A.9, Proposition B.1).

## Contents
- `ap-variance-conjecture.tex` — LaTeX source.
- `ap-variance-conjecture.pdf` — compiled A4 PDF.
- `verify_ap_variance.py` / `.out` — exact integer Python verifier and recorded output (`FNV1A_64=d0267d7ce358eed1`).
- `verify_ap_variance_c99.c` / `.out` — ISO C99 verifier and recorded output (byte-identical to Python).
- `ap_variance_certificate.lean` — Lean 4.35.0 integer coefficient identity and sign checker (does not formalize real numbers, $J$, the HJB integration, or Proposition B.1).
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproducing the checks
```bash
python3 -I -B verify_ap_variance.py
python3 -I -B -O verify_ap_variance.py
for n in 1 2 3 4; do python3 -I -B verify_ap_variance.py --negative "$n"; echo "rc=$?"; done

gcc -std=c99 -O3 -Wall -Wextra -Werror -o /tmp/verify_ap_c99 verify_ap_variance_c99.c -lm
/tmp/verify_ap_c99
for n in 1 2 3 4; do /tmp/verify_ap_c99 --negative "$n"; echo "rc=$?"; done
```
Lean 4.35.0 companion (requires Lean 4.35.0 toolchain):
```bash
lean -DwarningAsError=true ap_variance_certificate.lean
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25644126
