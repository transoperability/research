# RUN_RECORD — Version 1.0.2

- **Date (KST):** 2026-12-24
- **Concept DOI:** `10.5281/zenodo.25577960`
- **Previous Version:** `10.5281/zenodo.25577961` (v1.0.1)
- **Changes from v1.0.1:** Manuscript clarification and attribution revision only (no changes to `verification/*.py`, `verification/*.c`, or `proof_files/*.lean`).
  - Explicitly stated Hareesh–Rajan's refined Plotkin lower bound formula in Section 2 before Theorem 1.
  - Replaced `+50%` wording with asymptotic coefficient `2 -> 3` (referring finite-`t` values to Table 1); scoped general `2t` baseline in Section 1 to `k >= 2` (noting `k = 1` gives `r_w <= t`); scoped `[3, 4]` asymptotic range to `k >= 2t` with `liminf`/`limsup`; distinguished explicit `<= 5t` Construction 3 novelty from `O(t)` existence bounds.
  - Added explicit lower bound formula `3t + 11/3 - (4*sqrt(6)/3)*sqrt(t+1) - 2/(3*(M+1))` in Corollary 2(3), Abstract, and Open Questions.
  - Added sharpness remark `r_Syl(65537) = 5t - 5`, Table 1 `Opt. M*` smallest-attaining-`M` note, integrality step `qm < 4t + m <= 5t + 1 => qm <= 5t`, Plotkin window argument in `Decisive step`, and `https://www.transoperability.org/` to author metadata.

## Verification Outputs
- `python3 -I -S -B -W error verification/verify_afcc_hamming_weight.py`: `TOTAL_FNV1A_64=9c0e760f11db7de0`, `STATUS=PASS_ALL`
- `python3 -I -S -B -O -W error verification/verify_afcc_hamming_weight.py`: `TOTAL_FNV1A_64=9c0e760f11db7de0`, `STATUS=PASS_ALL`
- `python3 -I -S -B -W error verification/verify_afcc_hamming_weight.py --negative {1,2,3}`: exit code `1` on all 3
- `gcc -std=c99 -O3 -Wall -Wextra -Werror verification/verify_afcc_hamming_weight_c99.c`: `TOTAL_FNV1A_64=9c0e760f11db7de0`, `STATUS=PASS_ALL`
- `gcc -std=c99 -O1 -g -fsanitize=undefined -Wall -Wextra -Werror verification/verify_afcc_hamming_weight_c99.c`: `TOTAL_FNV1A_64=9c0e760f11db7de0`, `STATUS=PASS_ALL`
- `CROSS_LANG_XDIFF`: `0` (Python & C99 FNV-1a 64-bit digests identical across Suites A, B, C, and TOTAL)
- `pdflatex` (2-pass): `paper/main.pdf` (`7 pages`, `355241 bytes`, zero warnings/errors/overfull boxes)
- Note: `lean` compiler not present in this sandbox; `proof_files/*.lean` unchanged from v1.0.1.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25614808
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
