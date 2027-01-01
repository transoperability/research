# Constant-Size (3/4, 8)-Certificates for Clairvoyant Consistent Submodular Maximization

Version 1.0.5 (January 2, 2027). Author: Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com`).

Concept DOI: `https://doi.org/10.5281/zenodo.25672101`
Previous versions: v1.0.4 (`https://doi.org/10.5281/zenodo.25871175`), v1.0.3 (`https://doi.org/10.5281/zenodo.25773018`), v1.0.2 (`https://doi.org/10.5281/zenodo.25731568`), v1.0.1 (`https://doi.org/10.5281/zenodo.25679696`), v1.0.0 (`https://doi.org/10.5281/zenodo.25672102`)
License: `CC-BY-4.0`
Keywords: submodular maximization, consistent algorithms, clairvoyant certificates, recourse, B2AGI, Transoperability, Theory of Transoperability, ToT

This package follows Balkanski, Dütting, Fusco, Lattanzi, Norouzi-Fard, Svensson, and Zadimoghaddam, *Consistent Submodular Maximization with Full Foresight*, arXiv:2611.06223v1 (November 4, 2026), and the authors' companion note `docs/three_quarter_certificate.tex` (`github.com/epfl-thl2/project-consistent-submodular-full-foresight`, commit `7f6a57204a`, November 3, 2026).

## Main results

- **Theorem 1 (conditional on the authors' selector):** Every window instance with stages `0, ..., m` (`m >= 0`) admits a `(3/4, 8)`-certificate whose anchor has at most two nonzero coordinates, and every strict canonical coverage profile admits a `(3/4, 7)`-certificate, replacing the `(3/4, m + 3)` bound of Theorem 7. Table 4 breaks down piece counts case by case: `7` (strict) / `8` (general) is needed only when `r = L + 3` and the shortcut reaches only `e_{a_L}`.
- **Corollary 2 (corollary of Theorem 1 and Appendix B):** Substituting `L <= 8` into Appendix B yields `M = O((L + 1)/eta) = O(eps^{-1})` union-bound tests (since `eta propto eps`) and `O(eps^{-2})` worst-case recourse per arrival for `k >= K_eps = Theta(eps^{-3} log(1/eps))`. The small-`k` regime and the overall `O(eps^{-3} log(1/eps))` bound of Theorem 4 are unchanged.
- **Witnesses A, B, and C:** Witness A is a 5-atom strict canonical profile where `[e_0, e_2]` attains `min H_0 = 791/1080 < 3/4` at `z = 17/27`. Witness B is a scalar point at `V_a = 11/100`, `u_a = 39/50`, `u_s = 61/100` where the Pillar II scalar sufficient inequality fails with gap `-53/280000` (not a coverage profile; numerical threshold near `0.105`). Witness C is a 6-atom, 4-set coverage function with weights `1/4, 1/4, 1/4, 1/4, 1/2, 1/4` whose adjacent edges attain `min H_0 = 3/4` exactly and whose non-adjacent edges dip below `3/4` (not a canonical profile).

## Contents

- `clairvoyant_submodular_const_cert.pdf` — compiled manuscript (9 pages, A4, T1/Latin Modern, `pdflatex` / `pdfTeX-1.40.24`, `134,241` bytes, SHA-256 `a9c51fe6379526a73f208ecfe27c48ca03184b2a75af940c0c22b0e1b2c14a53`).
- `clairvoyant_submodular_const_cert.tex` — LaTeX source (`38,277` bytes, SHA-256 `ba1547d6a9cb8949bba3d36a49a42e35f5e3660e431baafb76ebaaffd7730e16`).
- `checks/` — Python, C99, and Lean 4 verifiers, six independent checkers, and `EXPECTED_OUTPUT.txt`.
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Running the checks

From the extracted archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error checks/verify_clairvoyant_const_cert.py
python3 -I -S -B -W error -O checks/verify_clairvoyant_const_cert.py
python3 -I -S -B -W error checks/verify_clairvoyant_const_cert.py --negative 1   # 1|2|3 exit 1; invalid args exit 2
python3 -I -S -B -W error checks/witnessA_profile.py
python3 -I -S -B -W error checks/witnessB_exact.py
cc -std=c99 -O3 -Wall -Wextra -Werror -pedantic -o /tmp/v checks/verify_clairvoyant_const_cert.c && /tmp/v
lean -DwarningAsError=true checks/verify_clairvoyant_const_cert.lean
```

Note: In C99, `--negative 1` is a stub that exits `1` without computing the polynomial (the Python verifier computes that polynomial). The triple-language verifier retains `d_cut = 41/200` to keep Python, C99, and Lean digests synchronized (`FNV1A_64=df44c887641612c3`); the manuscript widens the analytic Step 3 no-go cutoff to `491/2000` (narrowing Case B to `(491/2000, 1/4)`). Lean 4.35.0 verifies only scalar certificates, the no-go ceiling under the assumed selector fact, chain bookkeeping under hypotheses, and witness arithmetic; the bridge from polynomials to relay facts and to the selector is prose.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25873691
