# Changelog

## 1.0.3 (January 2, 2027)
- Defined `a_cross(d,v;M)` and `gamma_cross(d,v;M)` explicitly in closed form inside Corollary 1, corrected the wall-point membership notation, and added the example value `gamma_cross ≈ 6.225837 < gamma_max = 6.375` following post-release review.
- Aligned the manuscript title, PDF metadata, `CITATION.cff`, and `README.md` to "Global-in-gamma Root Separation..." and removed the page-1 version DOI line.
- Made `verify_kurt_global_ivt.py` CLI fail-closed (exit code `2` on unknown or extra arguments).
- Updated Table 1's caption to distinguish proof-established claims from verified checks, added the `ABOVE_WALL_DISCRIMINANT_COUNTEREXAMPLE` row, and cited that gate in Section 3.
- Completed the two-line squeeze proof for the large-gap asymptotic separation of `a_2(gamma) - a_*`.
- Updated Reference [3] (`doi:10.5281/zenodo.25466745`) to its registered title, noted `delta in [0.002, 0.35]` in Figure 1's caption, trimmed the abstract under 200 words, and added concept/prior-version DOI identifiers to `CITATION.cff`.

## 1.0.2 (January 1, 2027)
- Corrected the discriminant-sign remark at the end of Section 1 following post-release review: $\Delta_R > 0$ holds for every $\gamma < \gamma_{\max}$ and $\Delta_R = 0$ at $\gamma = \gamma_{\max}$, but the converse fails above the wall, as witnessed by the exact rational counterexample $(M,d,v)=(4,7/5,11/4)$, $\gamma_{\max}=51/8$, $\gamma=83/8$ ($R(-4)=81/2>0$, $R(0)=-7/2<0$, $R(1/2)=81/40>0$, $R(83/100)=-987093/2500000<0$, $\Delta_R=63164934/625>0$).
- Added Zenodo DOIs to the three companion series references in the bibliography (`10.5281/zenodo.25466745`, `10.5281/zenodo.25466768`, `10.5281/zenodo.25466787`).
- Extended `verify_kurt_global_ivt.py` with `ABOVE_WALL_DISCRIMINANT_COUNTEREXAMPLE=1/1` (`SUMMARY=5/5`).

## 1.0.1 (1 January 2027)
- Defined $\gamma = \mathbb{E}[X^3]$ and the kurtosis objective $\mathbb{E}[X^4]$ for zero-mean laws with $d = \mathbb{E}[|X|] \in (0,M)$ and $v = \mathbb{E}[X^2] \in (d^2,Md)$ in the abstract and introduction.
- Narrowed scope claims from "global" to "global-in-$\gamma$" along wall fibers $(a_{\max}, b_{\min}(a_{\max},M), \theta)$ with $0 < a_{\max} < M/2$ and $0 < \theta < 1$.
- Retitled Corollary 1 to "Confinement of the Optimal Root Window", added the lower bound $\gamma_{\mathrm{cross}}(d,v;M) < \gamma < \gamma_{\max}(d,v;M)$, and cited the branch-selection criterion $M(b-a) > 2a^2$ identifying $a_2(\gamma)$ over the wedge twin $a_3$.
- Strengthened Theorem 2(2) with strict positivity $R(a) > 0$ on $(-\infty, a_1(\gamma_{\max})]$ above the wall, added the large-gap asymptotic formula for $a_2(\gamma) - a_*$, and noted the equivalence with the cubic discriminant $\Delta_R$.
- Added external references (Karlin and Studden 1966; H\"urlimann 2015), standardized the `Use of AI tools.` disclosure, corrected `SHA256SUMS` in `README.md`, qualified representative verification scope in the abstract and Table 1, and extended `verify_kurt_global_ivt.py` with pivot-uniqueness and tail ($10M, 100M$) checks.

## 1.0.0 (21 December 2026)
- Initial release proving exact wall factorization, strict slope $\partial_\gamma R(a_{\max})=-a_{\max}\theta(M-2a_{\max})<0$, Vieta negative wall root $a_1(\gamma_{\max})<-M$, and exact pivot invariance at $a_*=Md/(2M-d)$ (Theorem 1).
- Established global real-rootedness, strict root interlacing $a_1(\gamma)<a_1(\gamma_{\max})<-M<0<a_*<a_2(\gamma)<a_{\max}<a_3(\gamma)$, monotone branch slopes, and strict negativity on $[a_*,\infty)$ above $\gamma_{\max}$ purely by the Intermediate Value Theorem (Theorem 2).
- Added optimal root window corollary (Corollary 1), Figure 1 pivot/interlacing visualization, and pure-`fractions` dual-mode verifier `verify_kurt_global_ivt.py`.
