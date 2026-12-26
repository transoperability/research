# Closed-Form Refined Plotkin Constants and a 4t - O(t^{2/3}) Asymmetric Lower Bound

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.3 (2026-12-25)
Target reference: Hareesh K. and B. Sundar Rajan, arXiv:2612.37558v1 (cs.IT, 36 pp.)
Prior symmetric upper/lower bounds: Ge, Xu, Zhang & Zhang, arXiv:2502.16983 (IEEE TIT 71(12), Dec. 2025)
Prior note (closed form on 2 <= M <= t+1): https://doi.org/10.5281/zenodo.25577961

## Contents
- `main.tex` — LaTeX source
- `afcc_weight_bounds_1.0.3.pdf` — compiled PDF
- `figures/fig_afcc_bounds.pdf` — Figure 1 (normalized bounds vs. t & t=5,000 reconciliation)
- `verification/verify_afcc_hamming_weight.py` — pure-Python verifier (FNV-1a `09d2577ab6ca39fd`)
- `verification/verify_afcc_hamming_weight.c` — ISO C99 verifier synchronized byte-for-byte with Python
- `verification/AfccHammingWeight.lean` — Lean 4 source (12 main theorems + 15 helpers, 0 sorryAx by text inspection; `lean` binary absent in verification sandbox; see Section 4 for scope limits)
- `verification/check_independent_afcc_weight.py` — independent checker (6/6 PASS; rejects unknown flags such as `--negative`)
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Quick Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_afcc_hamming_weight.py
python3 -I -B -O verification/verify_afcc_hamming_weight.py
gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic verification/verify_afcc_hamming_weight.c -o /tmp/lm50_c && /tmp/lm50_c
python3 -I -B verification/check_independent_afcc_weight.py
```

## DOI Lineage
- Concept DOI: https://doi.org/10.5281/zenodo.25580309
- Current archive version: 1.0.3
- Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25608697
- Earlier version (v1.0.0): https://doi.org/10.5281/zenodo.25580310
- Note for repository metadata: ensure the title uses capital letter `O` in `4t - O(t^(2/3))` (not digit `0`).

Prior release archive (v1.0.2): https://doi.org/10.5281/zenodo.25617924

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627971
