# Bezout Symmetry Breaking and the Exact Diagonally-Scaled Cut-Cone Characterization of All $S_p \times S_q$-Symmetric Lorentzian Matrices

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0  
**DOI:** `doi:10.5281/zenodo.25513012`

## Summary

This package contains the manuscript (`main.tex`, `main.pdf`) and pure-rational verification script (`scripts/verify_spsq_dcut.py`) resolving Open Question 2 of `doi:10.5281/zenodo.25404784` in full generality:

1. **Universal Cut-Balance & $\gcd(p, q)$ Dichotomy (Lemma 2.1, Theorem 2.2):** Every nonzero $C \in \mathrm{CUT}_n$ with $u \in \ker(C)$ satisfies $\sum u_i = 0$ and $\sum_{i \in S} u_i = 0$ on every active cut $S$. At the Lorentzian ceiling $ab/c^2 = pq/((p-1)(q-1))$, an $S_p \times S_q$-symmetric diagonal scaling succeeds if and only if $\gcd(p, q) > 1$.
2. **Single-Vertex Bezout Symmetry Breaking (Proposition 3.1, Lemma 3.2, Theorem 3.3):** For every coprime pair $3 \le p < q$, the unique Bezout triple $dq - pu = \pm 1$ ($1 \le d \le \lfloor (p-1)/2 \rfloor$) yields an explicit two-orbit cut decomposition matching all five orbits identically.
3. **Interior Shift Lemma & Full Equivalence (Lemma 4.1, Theorem 4.2):** For all $p, q \ge 2$ and all $a, b, c > 0$, $M_{p,q}(a, b, c) \in \mathcal{L}\mathrm{or}_{p+q}^+ \iff ab/c^2 \le pq/((p-1)(q-1)) \iff M_{p,q}(a, b, c) \in \mathcal{D}\mathrm{CUT}_{p+q} \iff M_{p,q}(a, b, c) \in \overline{\mathcal{Z}_{p+q}^{\mathrm{full}}}$.
4. **7-Point Non-Cut Metric Witness (Corollary 4.3):** $M_{3,4}(4/3, 3/2, 1) \in (\mathcal{M}\mathrm{et}_7 \setminus \mathrm{CUT}_7) \cap \mathcal{D}\mathrm{CUT}_7 \subseteq \overline{\mathcal{Z}_7^{\mathrm{full}}}$ with hypermetric excess $1$ and an explicit $8$-cut realization.

## Reproducing the Exact Rational Verification

```bash
python3 -I -B scripts/verify_spsq_dcut.py
python3 -I -B -O scripts/verify_spsq_dcut.py
python3 -I -B scripts/verify_spsq_dcut.py --negative   # expected exit code 2
```

## Build Record

- **PDF file:** `main.pdf` (9 pages, A4, 422163 bytes)
- **PDF SHA-256:** `f454f8ff0d94e01dbd8fbaeaf56189f2f6bdd9e496236cf0b062194a8b131f06`
- **Producer:** `pdfTeX-1.40.24`
- **CreationDate:** `Tue Dec 22 03:06:13 2026 UTC`
- **Verifier SHA-256:** `e514ca3f467d0229d89ce086d9a8723c47ba324de8bb4c17bef605ae6c8a5c35`
- **Verifier stdout SHA-256:** `c0775e9f271eb1a3c559022fff63efe6c0617ee5a7bc4a8eff71c3729b97d26c`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25513012
