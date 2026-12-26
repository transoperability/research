# Changelog

## 1.0.4 (25 December 2026)

- Must-fix 1: Added explicit elementary admissibility proofs for $\mu_-$ and $\mu_+$ in Section 1 ($v_{\mathrm{hi}} - v_R = dD/(2(2M - d)) > 0$, $a(v_R) = Md/(2M - d) < L \iff d < d_{\mathrm{harm}}$, $dp_L/da = -D/(2M(L - a)^2) < 0$, $p_a = D/(2M(L - a)) \ge D/(2LM) > 0$, and $v_R - v_L = d(M - L)D/((2L - d)(2M - d)) > 0$ with $L \leftrightarrow M$ giving $\mu_+$ admissibility).
- Must-fix 2: In Section 4 ``Settled'', restated the $0 < d < d_{\mathrm{harm}}$ premise, added $v \le v_{\mathrm{hi}}$ to the feasibility condition, and added explicit mass formulas plus monotonicity/non-negativity arguments for cases (a) and (b).
- Must-fix 3: Added companion series citations (`JungMin`, Concept DOI `10.5281/zenodo.25466550`; `JungSub`, Concept DOI `10.5281/zenodo.25466575`) in Remark 1, Section 4, and the bibliography.
- Recommended/optional polish: strengthened equality-uniqueness remark in Theorem 1, noted Section 4 cases (a)–(b) lie outside `verify_global_asym_max.py`, explained why $\{1, x, |x|, x^2\}$ fails to be a Chebyshev system, defined ``Global Width'' in Table 1, annotated $[4/3, 3/2]$ on Figure 1(b)'s x-axis, added `b2agi.com` and `transoperability.org` to Page 1 metadata, and cleaned organization labels from PDF `Keywords`.
- Verifier file `verify_global_asym_max.py` is byte-identical to v1.0.3. No theorem statement or witness value changed.

## 1.0.3 (23 December 2026)

- Post-release review revision correcting the derivative evaluation in Section 4 case (b) from $q'(L) = 5L^2 - c_2 < 0$ to $q'(L) = 6L^2 - c_2 < 0$ (since $c_2 = 3u^2 + 2Mu + M^2 > 6L^2$ for $u \ge L$ and $M > L$).
- Added the complete analytic proof of Corollary 1 using the piecewise-quartic minorant $Q(x) = x^4 - 3b^2 x^2 + 2b^3 x_+ + (3b^2 L - L^3) x_-$ on $[-L, M]$ with exact zero set $\{-L, 0, b\}$.
- Updated Page 1 author/version/DOI metadata (added `.org` URL, concept DOI and previous public version DOI header), harmonized `Acknowledgments.`, removed internal keywords from PDF metadata and `CITATION.cff`, and removed the stale version DOI and release-date field from `CITATION.cff`.
- No theorem statement, witness value, figure data, or verifier file changed.

## 1.0.2 (22 December 2026)

- Post-release review revision replacing the retracted open-problem statement in Section 4 with the complete closed-form characterization and dual certificates for the sub-threshold regime $v < v_R$ (cases (a) and (b)).
- Restructured Section 4 into the four-part Open Questions format (`Settled.`, `Open.`, `Decisive step.`, `Start here.`).
- Refined Remark 1 wording to clarify that the threshold $v_R = M^2 d/(2M - d)$ is set by $M$ alone while the maximum value itself depends on both $L$ and $M$.
- Updated Page 1 author/version metadata (added `.org` URL, full ORCID URL, `Previous public version DOI: doi:10.5281/zenodo.25511043`), removed bare `ToT` from PDF keywords, and renamed `AI Disclosure.` to `Use of AI tools.`.
- No theorem statement, witness value, figure data, or verifier file changed.

## 1.0.1 (22 December 2026)

- Post-release review revision repairing Case 2 in the proof of Theorem 1: corrected $r P'(s^2/r)$ to $r^2(r^2 - 1 - 2s - s^2) + 3s^4 = r^4 - r^2(1+s)^2 + 3s^4$ (restoring the omitted $2r^2 s^2$ term) and replaced the invalid lower bound with a closed-form quadratic positivity certificate on $[0, s^2/r]$.
- Corrected the polynomial division scaling factor from $L^3$ to $L^4$ in $M S_{\max}(x) = (x - M) L^4 P(x/L)$.
- Added explicit definitions of the reference laws $\mu_+$ and $\mu_3^L$ in Section 1 and clarified Section 3 verification coverage wording.
- Extended `verify_global_asym_max.py` with exact $L^4$ scaling and Case 2 certificate checks (`SUMMARY=7/7`), including $(r, s) = (3/2, 1/2)$ and $(2, 197/200)$.
- Fixed `README.md` checksum filename reference (`SHA256SUMS`).

## 1.0.0 (21 December 2026)

- Initial public-format release (`doi:10.5281/zenodo.25466565`).
- Proved the global unpinned fourth-moment maximum over all zero-mean measures on `[-L, M]` for `v_R <= v <= v_hi` via piecewise-quartic dual polynomial `S_max(x) <= 0` in `{1, x_+, x_-, x^2}`.
- Explicitly contrasted upper vs. lower cutoff asymmetry and stated the complete unpinned global sandwich `E_{mu_3^L}[X^4] <= E[X^4] <= E_{mu_-}[X^4]`.
- Added pure exact rational verifier (`verify_global_asym_max.py`) and 300 DPI PNG Figure 1 (`raw/make_fig1.py`).
