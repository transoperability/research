# Large-Step Proximal Gradient and Middle-Regime Gradient Descent Rates under the Polyak–Łojasiewicz Inequality

Version 1.0.1 (December 24, 2026) · Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)

- Websites: https://www.transoperability.com/ · https://www.transoperability.org/
- Preprint: concept DOI https://doi.org/10.5281/zenodo.25573157 (prior version v1.0.0: https://doi.org/10.5281/zenodo.25573158)

## Contents

- `pl-rates-pgd-gd-1.0.1.pdf` — Compiled manuscript (A4, PDF)
- `paper/main.tex` — LaTeX source
- `verification/verify_pl_rates_pgd_gd.py` — Pure stdlib exact-rational verifier (read-and-print only)
- `verification/verify_pl_rates_pgd_gd.c` — ISO C99 mirror verifier
- `verification/check_independent_pl_rates.py` — Independent exact-`Fraction` checker (`14/14` checks + `--mutate 1..4`; unified step-0.01 grid: `441/450` at `m=0`, `657/657` at `m=1`)
- `proof_files/PlRatesPgdGd.lean` — 12 Lean 4 integer-algebra theorems (0 `sorry`; `thm04`/`thm05` assume core inequalities `hI1`/`hI3` as hypotheses; analytic envelope, interpolation, and integration steps not formalized; `lean` compiler not present in the packaging environment)
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_pl_rates_pgd_gd.py
python3 -I -S -B -O -W error verification/verify_pl_rates_pgd_gd.py
python3 -I -S -B -W error verification/check_independent_pl_rates.py
gcc -std=c99 -O2 -Wall -Wextra -Werror -pedantic verification/verify_pl_rates_pgd_gd.c -o /tmp/verify_pl_c && /tmp/verify_pl_c
```

Expected checksum line: `TOTAL_FNV1A_64=19420a5fb03b0f43`, `STATUS=PASS_ALL`.

## Status & Attribution Note

- **Unconditionally proved:** dual cocoercivity (`Proposition 1`), algebraic integrating-factor and switching identities (`Proposition 2`, `Corollary 1`), exact 1D GD contraction rate on `(0, 2/L)` (`Theorem 1`), and strict concavity / exact `[2mu, 2L]` maximization of `H(u)` (`Proposition 3`).
- **Conjectured (open for `gamma*L > 1` / `d >= 2`):** worst-case validity `F_1/F_0 <= R_our` (`Conjecture 1`) and `F_1/F_0 <= H(u)` (`Remark 2`).
- Regime 2 (`(s-1)^2 / ((s-1)^2 + s*mu*(2-s))`) and the endpoint split points `3/2` (`m = 0`) and `sqrt(3)` (`m = L`) are attributed to Kong, Jiang, and He (arXiv:2411.11628v2, Theorems 3 and 1). Cortild and Ketels's middle-regime sharpness remark is cited accurately as **Remark 3.3** (arXiv:2612.26582v1).

Concept DOI: https://doi.org/10.5281/zenodo.25573157 · Prior version (v1.0.0): https://doi.org/10.5281/zenodo.25573158

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25608742
