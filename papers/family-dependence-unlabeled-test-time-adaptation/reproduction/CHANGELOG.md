# Changelog

## 1.0.2 (December 26, 2026)
- Narrowed Theorem 1(1A) scope from `every D in G'` to `every D in {D_0, D_1, ..., D_d, D_1', ..., D_d'}` and added the counterexample `D* = delta_{(x_0, 1-b_0)}` (leaves `gdim = d` unchanged while defeating both switch positions). Clarified the Abstract wording accordingly.
- Fixed the remaining Footnote 3 misattribution in Section 1: Footnote 3 (p. 11 of DHS2025) records label agreement `h(x_0) = b` for all `h in H`; the outside-support condition is additional.
- Expanded three compressed proof steps: (i) exact `u >= ceil(ln(1/gamma)/ln(1/lambda))` in Theorem 1(1A)'s proof (with the `1 - lambda` bound noted a fortiori); (ii) explicit error-mass accounting (`> d/4`, `ceil(m/2) > d/4`, `Pr[Bin(m, 1/2) >= ceil(m/2)] >= 1/2`) and zero-hit event inclusion in Theorem 1(1B)'s proof; (iii) explicit `D_0` exclusion in Theorem 3(2)'s proof that `gdim = d`.
- Unified the exact formula `u = ceil(ln(1/gamma)/ln(1/lambda))` in the Abstract and Open Questions (Settled).
- Noted in Theorem 2(d) that `tau = 1/2 + B_k - eps > 1/2` lies outside the `tau <= 1/2` regime of DHS2025, and added the trivial `d = 2` remark to Theorem 2(b)'s proof.
- Corrected `[STC1999]` bibliography entry to *Computational Learning Theory (EuroCOLT 1999), Lecture Notes in Computer Science 1572, Springer, 1999*.
- Defined `D_j'(A) := (D_j')_X(A)` as input marginal mass in Theorem 3(1)'s proof.
- Verified p. 1 header (`www.transoperability.com` and `www.transoperability.org`, `Version 1.0.2`, Concept DOI `10.5281/zenodo.25616459`, Previous v1.0.1 `10.5281/zenodo.25631349`) and clean topical `pdfkeywords` in both `.tex` and compiled PDF (`pdfinfo`).
- Optimized the exhaustive 81-domain fiber check in `scripts/check_independent_domain_shattering.py` with exact integer bitmasks and downward-closure pruning so the full 142-check suite runs in ~0.10 s instead of timing out (>100 s). `verify_dwork_2506_16704.py`, `verify_dwork_2506_16704.c`, and the Lean 4 file are unchanged from v1.0.1.

## 1.0.1 (December 25, 2026)
- Added the explicit label-agreement hypothesis $h(x_0)=b_0$ ($\forall h \in \mathcal{H}$) to the Abstract, smallest worked example, and Theorem 1(1A), and corrected Footnote 3 attribution (label agreement, not outside-support).
- Defined the learner model, quantifiers ($\gamma \in (0,1/8)$, $\delta \in (0,1/4)$, $n \ge 1$), no-test-time-information condition, explicit $\mathcal{P}_b$ construction, and same-family improper separation in Theorem 3(2) and its proof.
- Corrected prior-work attributions: DHS Theorem 4.3 attributed to Alon, Hanneke, Holzman, and Moran (Sauer--Shelah--Perles lemma for partial concepts); DGH (arXiv:2610.40468v1) Theorem 12 placed in Section 5 and Section 6 described as relaxed benchmarks with $\tau+\eta$ slack (Theorem 14).
- Expanded Theorem 1(1B) counting proof with explicit reverse-Markov/Markov steps and inner probability definition; noted pair-exclusion contradiction explicitly; added exact $u = \lceil \ln(1/\gamma)/\ln(1/\lambda)\rceil$ in Theorem 1(1A); added boundary $d$ proof in Theorem 2(b) and $\mathcal{H}$ definition in Theorem 2(d); strengthened Remark 3a to $\tau^\star_{\mathcal{P},\mathcal{H}} \le \tau-\alpha$.
- Fixed Open Questions: clarified Question B scope (Theorem 3 does not close Claim 4.5), narrowed the $\tau$-exponent open statement to remove the unproved $\Omega(\tau^2/\alpha^2)$ lower bound claim, and updated the Abstract wording ("among the questions in Section 7").
- Widened `tag_buf` in `scripts/verify_dwork_2506_16704.c` to 256 bytes to eliminate `-Wformat-truncation` warnings under `-Werror`, updated stale `4n` comment in `scripts/check_independent_domain_shattering.py`, and added optional Lean 4 replay command to `README.md`.
- Updated p. 1 header (`www.transoperability.org`, `December 25, 2026`, `Version 1.0.1`, Concept DOI `10.5281/zenodo.25616459`, Previous v1.0.0 `10.5281/zenodo.25616460`), `pdfkeywords`, and renamed top-level archive folder to `family-dependence-unlabeled-adaptation-1.0.1/`.

## Version 1.0.0 — December 24, 2026

Initial public release:
- Framed Question A of arXiv:2506.16704v3 (p. 20) as family-dependent via two contrasting constructions (anchor-separated collapse to zero labeled domains vs. marginal-matched point-mass lower bound at exact threshold tau), noting that the full characterization remains open.
- Credited prior results precisely: Definitions 3.1, 3.2, 4.1 (p. 7), Claim 4.5 Eq. (14) (p. 12), Eq. (15) (p. 12) and p. 13 computation, Footnote 3 (p. 11), disjoint-marginals remark (pp. 2, 10), and Theorems 4.1, 4.3, 4.4, 5.1–5.2 of Dwork, Hu, and Shao (arXiv:2506.16704v3, NeurIPS 2025).
- Cited follow-up work Dwork, Ghasemi, and Hu (arXiv:2610.40468v1; Theorem 12, p. 22; Section 6, pp. 23–24).
- Credited the single-marginal ceiling `gdim < 1/alpha^2` to the classical linear fat-shattering bound (Gurvits; Bartlett–Shawe-Taylor; Shawe-Taylor–Cristianini, COLT 1999) and the marginal-matched lower-bound technique to Ehrenfeucht–Haussler–Kearns–Valiant (1989).
- Stated exact constants: `ln(1/(2 delta))/(8n)` in Theorem 1(1B) and `floor(d alpha^2) + 1` distinct marginals in Theorem 2(c).
- Stated the three-region separation hypothesis (Theorem 3) in terms of some `h_F in H` that is `(tau - alpha)`-good on all companions.
- Added explicit scope disclosures for verifier suites S2 and S4 and for the integer-arithmetic-only Lean 4 file.

## 1.0.0 (December 25, 2026)
- Corrected the bibliography title of `arXiv:2610.40468v1` to *Rural Readiness: Domain Generalization with Adversarially Chosen Domains*.
- Added DOIs to the Ehrenfeucht--Haussler--Kearns--Valiant (1989), Bartlett--Shawe-Taylor (1999), and Shawe-Taylor--Cristianini (1999) references.
- Recompiled PDF and refreshed `SHA256SUMS`; all verification scripts and logs are preserved byte-identically from `1.0.0`.
