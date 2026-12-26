# Universal Asymptotic Gap Theorem and Product-Grid Factorization for Arbitrary Coprime Pairs {a, b} x {r, s}

**Version:** 1.0.3 (December 24, 2026)  
**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Contents
- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled PDF (US Letter).
- `verification/verify_self_w2_p01_oq38.py` — Pure-integer dual-mode verification script (standard library `sys` only; zero floats, zero divisions `/`, `//`, `%`).
- `SHA256SUMS.txt` — SHA-256 checksums for package contents.

## Changelog
### Version 1.0.3 (post-release review)
- Replaced the shorthand definition of $M_{\mathrm{env}}^{(p,*)}$ in Section 1 with the explicit box-quantified minimum over $N \in \mathbb{Z}_{\ge 0}^k$ such that for every residue $r \in \{0,\dots,a_p-1\}$ there exists $c \in \mathcal{R}_p(r)$ with $c_j \le N_j$ for all $j \ne p$.
- Updated Section 3 (`Series Status and Open Questions`) to reflect subsequent sharpening of the product-grid decoupling threshold (`doi:10.5281/zenodo.25553430`) and the intermediate-band lower bound $\mathrm{gap}_{a,b}(x) \ge x - ab$.
- Cited Brauer--Shockley explicitly in Section 1, removed uncited bibliography entries (Johnson, Rødseth), cited the preceding `{2,3} x {r,s}` paper in the body, and added verified DOIs (`doi:10.5281/zenodo.25416021`, `doi:10.5281/zenodo.25553430`).
- Updated version label in the title header to `Version 1.0.3` and date to `December 24, 2026`. Verification script unchanged (30/30 PASS, dual-mode diff 0, negative control 28/30 exit 1).

### Version 1.0.2 (post-release review)
- Corrected the $x = ab$ case in the proof of Theorem 2: replaced the false claim that every $w \in \mathrm{Ap}(\langle ab,a,b\rangle;ab)$ satisfies $w < ab$ with the exact $(b, -a)$ trade contradiction showing that $w - ab \notin \langle a,b\rangle$ forces a unique representation in $\langle a,b\rangle$ (zero ties, $\mathrm{gap}_{a,b}(ab) = 0$). All theorem statements, the converse direction, and the verification script remain unchanged.
- Updated version label in the title header to `Version 1.0.2`.

### Version 1.0.1 (post-release review)
- Scoped `At a Glance` ("Exact scope") and Section 3 ("Open Questions") to state the exact hypotheses `r, s >= ab` for the product-grid factorization and `r, s >= 2ab - a - b + 1` for the closed linear form, noting that `r < ab` or `s < ab` (with the verified counterexample `(a,b)=(2,3), (r,s)=(4,5)`) and `ab < r, s <= 2ab - a - b` remain open.
- Corrected the opening congruence argument in the proof of Theorem 3 to work modulo the pivot `ur` (`kvr == r * (kv mod u) (mod ur)`), which holds regardless of `gcd(u,r)`, and wrote out the explicit Apéry-set bijection `{0,...,u-1} x Ap(<r,a,b>; r) -> Ap(S; ur)` with the minimality inequality `mrs >= rs > (ab-v)r = (u-1)vr >= kvr`.
- Added `Version 1.0.1` to the title header and updated date to December 22, 2026.

## Verification
```bash
python3 -I -B -W error verification/verify_self_w2_p01_oq38.py
python3 -I -B -O -W error verification/verify_self_w2_p01_oq38.py
python3 -I -B -W error verification/verify_self_w2_p01_oq38.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25553394

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25603665
