# Mirror-Shell Law on the Verified Grid: Empty Shell q = p_L, Exact Residue Intervals, and Ramp-and-Cap Saturation Across Odd Left-Branch Echo Levels (Version 1.0.6)

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
**Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
**Date:** December 25, 2026
**Concept DOI:** `doi:10.5281/zenodo.25469275`
**Previous public version (1.0.5):** `doi:10.5281/zenodo.25620806`
**Earlier public version (1.0.4):** `doi:10.5281/zenodo.25616394`

## Revision Notes (1.0.5 -> 1.0.6)

- **PDF metadata hygiene (`paper/main.tex`):** Actually removed the remaining non-domain tags (`B2AGI, Transoperability, Theory of Transoperability, ToT`) from `pdfkeywords` so the compiled PDF matches the v1.0.5 README statement (`pdfinfo` verified).
- **Author block & version links:** Added `https://www.transoperability.org/` alongside `.com` on page 1 and updated header version/DOI references to `1.0.6` (prior public release v1.0.5: `doi:10.5281/zenodo.25620806`).
- **Exploratory out-of-grid data (Abstract & Section 4):** Added reported exploratory figures for $(w,p_L,m)=(3,7,20)$ (total gap $300$, empty shells $q=14,21$) and $(5,11,21)$ (total gap $604$, empty shells $q=11,22$) in Open Question 4, and parity separation examples ($w=4,p_L=7$ onset $(3,6,6,5)$ vs. $p_L=8,w=3$ total gap $18 \ne 23$) in Open Question 2. Verification script and figure are unchanged from v1.0.5.

## Revision Notes (1.0.4 -> 1.0.5)

Following post-release technical review:
- **CRITICAL — Corrected `(S:K(S))` shift relation (§1):** Clarified that under $K(S) = \Omega_S + F(S)$, the colon ideal shifts as $(S:K(S)) = \Omega_S^{-1} - F(S)$, while the trace $\mathrm{tr}(K(S)) = K(S) + (S:K(S)) = \Omega_S + \Omega_S^{-1}$ is shift-invariant and agrees with $\mathrm{tr}(S)$ of `[HHS2021]`.
- **Slice-to-verifier equivalence bridge (§1):** Added the explicit derivation from $\mathrm{tr}(K(S)) \subseteq S$ ($t_r \ge a_r$) showing that $t_r \le a_r < c_r$ is equivalent to the verifier's $t_r = a_r$ and $c_r > a_r$, together with the derivation of $t_r$.
- **Figure & metadata hygiene:** Regenerated `paper/fig_mirror_shell.png` replacing panel (a) title with *"Mirror-shell profile on the verified grid"*, and removed remaining non-domain tags (`B2AGI, Transoperability, Theory of Transoperability, ToT`) from `pdfkeywords` in `paper/main.tex`.
- **Exposition & DOI labels:** Added concept DOI provenance for the $p_L = 7$ mirror-gap phenomenon and distinguished the gap $\mathrm{tr}(K(S)) \setminus (S:K(S))$ from the residue $\operatorname{res}(S) = |S \setminus \mathrm{tr}(K(S))|$ of `[HHS2021]` in the Abstract; cleaned duplicate DOI labels in `README.md`.

## Contents

- `paper/main.tex` — LaTeX source (A4 paper, `hyperref` metadata).
- `paper/main.pdf` — Compiled manuscript (sole PDF in this archive).
- `paper/fig_mirror_shell.png` — Two-panel figure illustrating the mirror-shell profile on the verified grid and linear total-gap growth.
- `verification/verify_mirror_shell.py` — Standalone pure-integer verifier (`sys` only; zero floats, zero division/modulo operators, zero `assert` statements).
- `SHA256SUMS` — SHA-256 digests of all package files.

## Verification

Run the verifier in both standard and optimized modes, and confirm byte-identical output with exit code `0`:

```bash
python3 -I -S -B -W error verification/verify_mirror_shell.py
python3 -I -S -B -O -W error verification/verify_mirror_shell.py
# Expected: TOTAL: 444/444 (STATUS: PASS, exit code 0)

python3 -I -S -B -W error verification/verify_mirror_shell.py --negative
# Expected: TOTAL: 0/444 (NEGATIVE_CONTROL: REJECTED_AS_EXPECTED, exit code 1)

python3 -I -S -B -W error verification/verify_mirror_shell.py --bogus
# Expected: usage error (exit code 2)
```

Concept DOI: https://doi.org/10.5281/zenodo.25469275

Previous public version (1.0.5): https://doi.org/10.5281/zenodo.25620806

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25633799
