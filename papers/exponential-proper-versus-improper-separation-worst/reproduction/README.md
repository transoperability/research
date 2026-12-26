# Exponential Proper-versus-Improper Separation and a Worst-Case Width-$x$ Threshold for Sorting from Conditionally Noisy Counterexamples

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/
ORCID: 0009-0007-6512-3326
Date: December 26, 2026
Version: 1.0.4

## Contents

- `paper/main.tex` — LaTeX source of the manuscript.
- `paper/main.pdf` — Compiled A4 PDF (10 pages, 442,797 bytes, SHA-256 `a62f310a0ef255a1fd1ad46407ef85d30796899e3db893b8556149bdb5df8866`; pdflatex 3 passes. Previous v1.0.3 deposited PDF was 10 pages, 142,613 bytes via Tectonic/xdvipdfmx, SHA-256 `a1a25257a11bb31ec0cdd9d939adfe280f03c65792681aeeb814d1ead801cb1e`; its pdflatex candidate build was 442,582 bytes, SHA-256 `ee03f4a222fe9d42b34be6164319e32673117b932d72dbc6f648df3a16d40886`).
- `code/verify_alon_moran_2608_21579.py` — Pure-integer Python 3 verifier (imports only `sys`; 123 checks across 6 suites; `--negative 1|2|3` exit with code 1; invalid CLI arguments exit with code 2).
- `code/verify_alon_moran_2608_21579.c` — C99 companion using the `__int128` extension (integer arithmetic only; bit-identical stdout to Python; `--negative 1|2|3` exit with code 1; invalid CLI arguments exit with code 2).
- `code/check_independent_conditional_noise.py` — Independent Python checker (52,491 checks, 0 failures; `--mutate 1|2|3` exit with code 1; invalid CLI arguments exit with code 2).
- `lean/alon_moran_2608_21579_phase_transition.lean` — Lean 4 core file covering cleared-denominator integer arithmetic only (Theorems 10, 13, 14 are trivial integer-arithmetic identities; does not formalize the probabilistic coupling or combinatorial antichain-chord arguments).
- `CHANGELOG.md` — Version history.
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.md` — Reproducibility log.
- `SHA256SUMS` — SHA-256 digests of all package files except `SHA256SUMS` itself.

## Reproduction

```bash
python3 code/verify_alon_moran_2608_21579.py
gcc -std=c99 -O2 -Wall -Wextra -o verify_c code/verify_alon_moran_2608_21579.c && ./verify_c
python3 code/check_independent_conditional_noise.py
```

Both `verify_alon_moran_2608_21579.py` and the compiled C99 + `__int128` binary output:

```text
SUITE1_PASS checks=38
SUITE2_PASS checks=35
SUITE3_PASS checks=28
SUITE4_PASS checks=6
SUITE5_PASS checks=9
SUITE6_PASS checks=7
TOTAL=123 FNV1A_64=3b3468130b8053a1
```

## Notes

- Lean 4 was not installed in the build environment; the `.lean` file is preserved verbatim from the source archive with matching SHA-256.
- Prior work cited: Alon, Moran, and Moran (arXiv:2608.21579v1), Emamjomeh-Zadeh and Kempe (arXiv:1710.05422), and Emamjomeh-Zadeh, Kempe, and Singhal (arXiv:1503.00805).

Concept DOI: https://doi.org/10.5281/zenodo.25585333 · Previous version (1.0.3): https://doi.org/10.5281/zenodo.25632194 (1.0.2: https://doi.org/10.5281/zenodo.25617406)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25644789
