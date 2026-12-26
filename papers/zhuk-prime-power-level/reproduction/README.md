# A Prime-Power Level for Zhuk's Universal CSP Algorithms

- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
- **Date:** December 25, 2026
- **Status:** Preprint (Version 1.0.1)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25617168 (supersedes v1.0.0, https://doi.org/10.5281/zenodo.25617169)
- **Primary References:**
  - Dmitriy Zhuk, *Universal algorithms for the Constraint Satisfaction Problem*, arXiv:2612.39321v1 (54-page PDF numbering).
  - *Heterogeneous prime-level upper bound for Zhuk universal CSP term criteria*, GitHub issue 283 (December 24, 2026, 10:11:45 UTC): https://github.com/the-omega-institute/trureturing-research/issues/283

## Summary

This short note presents the uniform-level formulation of the heterogeneous prime-level bound $D = \max_{p \le n} p^{a_p - 1} = k_{\mathrm{pp}}(n)$ recorded publicly on December 24, 2026 (GitHub issue 283; priority for the bound rests with that record). It restates the replacement of $\lfloor n/2 \rfloor$ by $k_{\mathrm{pp}}(n)$ in Zhuk's Theorems 1.1, 1.4, and 2.12(1,2), and $\lfloor n/2 \rfloor + 1$ by $k_{\mathrm{pp}}(n) + 1$ in Corollary 1.3, without re-proving the full heterogeneous propagation machinery inside this note. This is an upper bound only: $n/4 < k_{\mathrm{pp}}(n) \le \lfloor n/2 \rfloor$, $\liminf_{n\to\infty} k_{\mathrm{pp}}(n)/\lfloor n/2 \rfloor = 1/2$, and Open Question 1 remains open. Equality $k_{\mathrm{pp}}(n) = \lfloor n/2 \rfloor$ holds if and only if $n \le 3$, $n = 2^a$, or $n = 2^a + 1$.

The paper also provides self-contained proofs of (i) the arithmetic of $k_{\mathrm{pp}}(n)$ (including representative reductions such as $15 \mapsto 4$, $31 \mapsto 9$, $255 \mapsto 81$), (ii) the Sylow-orbit bound (Lemma 3.1), (iii) a weight-$1$ $(\mathbb{Z}_N, k)$-weight-symmetry obstruction and block-arity binomial divisibility ($b = p^{a-1}\prod_{q \neq p} q^{e_q}$ with $q^{e_q} > k$, avoiding the $n=8$ failure $\binom{420}{3} \equiv 2 \pmod{3}$), and (iv) an elementary family of $2$-nilpotent loops $\mathcal{L}_{p^a}$ with $\operatorname{Mlt}(\mathcal{L}_{p^a}) \cong \mathbb{Z}_p \wr \mathbb{Z}_{p^{a-1}}$ of nilpotency class $p^{a-1}$ (distinguished from Semanišinová–Stanovský arXiv:2207.13490 Example 3.5, which has $\operatorname{cl}_{\mathrm{cn}}=2$, $\operatorname{cl}_m=3$, $\operatorname{cl}_{\mathrm{sn}} \ge 4$; crediting Liebeck and Kaloujnine; yielding no new instance of Zhuk's Theorem A.13).

## Contents

- `zhuk-prime-power-level-1.0.1.pdf` — compiled preprint PDF
- `zhuk-prime-power-level-1.0.1.tex` — LaTeX source
- `verify_zhuk_2612_39321.py`, `verify_zhuk_2612_39321.out` — pure-integer Python verifier (60/60 PASS, `FNV1A_64=8f45c7be59c2cfd3`, strict CLI exit 2)
- `verify_zhuk_2612_39321_c99.c` — C99 counterpart (60/60 PASS, identical output, compiles cleanly under `-Wall -Wextra -Werror`, strict CLI exit 2)
- `check_independent_zhuk_level.py`, `check_independent_zhuk_level.out` — independent checker (A–F)
- `zhuk_2612_39321_csp_level_lean4.lean`, `zhuk_2612_39321_csp_level_lean4.out` — Lean 4.35.0 arithmetic/stand-in model verification (archived, not locally recompiled; no `sorryAx`; 13 of 16 theorems use `Classical.choice`)
- `README.md`, `CITATION.cff`, `SHA256SUMS`

## Reproducibility & Runtime Notes

```bash
python3 -I -B verify_zhuk_2612_39321.py
python3 -O -I -B verify_zhuk_2612_39321.py
python3 -I -B verify_zhuk_2612_39321.py --negative 1
gcc -std=c99 -O2 -Wall -Wextra -Werror -o verify_zhuk_c99 verify_zhuk_2612_39321_c99.c && ./verify_zhuk_c99
python3 -I -B check_independent_zhuk_level.py
```

Note on runtime: `check_independent_zhuk_level.py` takes approximately **160 seconds** on typical desktop hardware (and longer on slower single-core environments, primarily due to large binomial computations in Check C up to $n=200$ and lower-central-series enumeration for $p^a = 27$ in Check E).

Concept DOI: https://doi.org/10.5281/zenodo.25617168

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25627965
