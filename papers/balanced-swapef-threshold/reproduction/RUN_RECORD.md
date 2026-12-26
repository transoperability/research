# Build and Verification Record

- **Manuscript:** Balanced Swap-Envy-Free Allocations at the Threshold q = 2t + 1: Small Numbers of Agents and Explicit Failure Bounds
- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Version:** 1.0.1 (supersedes Version 1.0.0, doi:10.5281/zenodo.25555350)
- **Concept DOI:** 10.5281/zenodo.25555349

## PDF Build Record
- **File:** `paper/balanced-swapef-threshold-1.0.1.pdf`
- **Compiler:** `pdflatex` (3 passes, 0 errors, 0 warnings, 0 overfull boxes)
- **Producer:** `pdfTeX-1.40.24`
- **CreationDate:** `Fri Dec 25 06:20:47 2026 UTC`
- **Pages:** `7` (`595.276 x 841.89 pts (A4)`)
- **Byte size:** `488297`
- **SHA-256:** `09a9f3866ac8589f862c3186a5be148e0998f3dc7dad443e49e2ac003d738c7f`

## Verification Record
- **Python verifier:** `verification/verify_balanced_swapef.py` (`SHA-256: f62fa32e39b5bb09e610563a0ccf187ae78fa06ef6ac6083985373041270a3ca`, byte-identical to Version 1.0.0)
  - `python3 -I -S -B -W error verification/verify_balanced_swapef.py`: exit `0`, empty stderr
  - `python3 -O -I -S -B -W error verification/verify_balanced_swapef.py`: exit `0`, empty stderr, byte-identical stdout
  - Exact stdout: `BALANCED_SWAPEF_VERIFIER_PASS j63=19/20 n5=1680/420420 j84=35/0/41 lll=3,24,317,4473,64879 ub=22529/19729 neg=4/4`
  - `--negative` control: exit `2`, empty stderr, stdout `NEGATIVE_REJECTED: n=6 violates n(n-1) <= C(6,3) (30 > 20)`
- **ISO C99 verifier:** `verification/verify_balanced_swapef.c` (`SHA-256: 1672efba50a7d751f19d5122409bcae558f118ded925ccb92db9e83a4ca8352b`, byte-identical to Version 1.0.0)
  - `gcc -std=c99 -O3 -Wall -Wextra -Werror` vs `gcc -std=c99 -O1 -fsanitize=undefined -Wall -Wextra -Werror`: exit `0`, empty stderr, byte-identical stdout (`BALANCED_SWAPEF_C99_VERIFIER_PASS`, `NEG_CONTROLS: 4/4 CAUGHT`)
- **Companion Lean 4 file:** `verification/BalancedSwapEF.lean` (`SHA-256: 31f2c9bd14c118d3f712f88a255345b7ee0ae4e4a218e7332400620dec3f4395`, byte-identical to Version 1.0.0)
  - Pure `Init` Lean 4 formalization (zero Mathlib, zero `sorry`); Lean 4 was not installed in this build container, so local `lean` compilation was not re-executed here.
- **Prior literature search:** arXiv and Zenodo queried on 23 December 2026; public index check of `balanced-ef1-addendum.pdf` performed on 25 December 2026 (no prior explicit finite-$n$ threshold at $q = 2t + 1$ found beyond Cookson et al., `arXiv:2612.29275v1`; MathSciNet and Google Scholar were not queried directly).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25651209
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
