# Changelog

## 1.0.0 — December 24, 2026

- Initial manuscript and verification package for the conditional-$p$ counterexample sorting model of Emamjomeh-Zadeh and Kempe (arXiv:1710.05422) and Alon, Moran, and Moran (arXiv:2608.21579v1, Section 6, pp. 27–28).
- Proves Theorem 3 (exponential lower bound $\frac{1}{4}\exp(m \cdot D_{\mathrm{KL}}(p \| 1/r))$ on $A_r^{\oplus m}$ and $2^{\Omega(n)}$ for unrestricted rankings at any fixed $p \in (0, 1/2)$). [Attribution corrected in 1.0.1: this settles that noisy arbitrary-swap ranking learning is exponential; Emamjomeh-Zadeh and Kempe's stated future-work question (§3.4, p. 15) remains open.]
- Records explicit antichain-chord acyclicity proof (Lemma 1) and routine KL-tuned subcritical proper upper bounds (Theorem 2).
- Credits Theorem 1 (Littlestone–Warmuth, p. 6; rate $\ln 2 - H(p)$ of Emamjomeh-Zadeh, Kempe, and Singhal, arXiv:1503.00805), width-2 $k$-lie bounds (Alon, Moran, and Moran, p. 27), and sharpness of $1 - 1/x$ (Condorcet rotation family, Theorem 4.5 p. 19 / p. 27 and EZK Theorem 3.9 p. 15).
- Clarifies that $1/x$ is the worst-case threshold over width-$x$ posets (not a per-poset threshold), that $p = 1/x$ is open, that the C verifier uses C99 + `__int128`, and that the Lean 4 file covers integer arithmetic only.
- Includes verified Python, C99 + `__int128`, independent checker, and Lean 4 arithmetic companion files.

## 1.0.1 (2026-12-24)
- Post-release review updates (all verification scripts unchanged from 1.0.0):
  - Corrected Emamjomeh-Zadeh & Kempe (arXiv:1710.05422, Section 3.4, p. 15) attribution in Abstract, Introduction, Summary item 1, and Remark 2, and noted the sign convention (their p > 1/2 is correct-feedback probability 1 - p).
  - Defined improper tournament queries, termination rule, and past-only filtration F_{t-1} (excluding round-t oracle coins) in Section 2 Definition 1.
  - Added explicit p = 0 hard-halving lines in the proofs of Theorems 1 and 2, specified the oracle variant in Theorem 2(b), and clarified the tuned choice gamma = 2/alpha in Theorem 2(c).
  - Restricted the worst-case width-x critical threshold statement to x >= 3 as n -> infinity (noting x = 2 is subcritical for all p < 1/2).
  - Corrected the adjacent-swap consistency rationale in Remark 2 (oracle is not restricted to adjacent feedback).
  - Clarified proper-learner terminology (linear-order queries), coupling termination round t = tau(u), parameter condition footnote for p >= 4/sqrt(n), and computational efficiency in Open Questions.
  - Synchronized Version 1.0.1 and Concept DOI 10.5281/zenodo.25585333 (prev. v1.0.0: 10.5281/zenodo.25585334).

## 1.0.2 — December 25, 2026
- Post-release review updates (all verification scripts and Lean 4 file unchanged from 1.0.0):
  - Marked the 1.0.0 CHANGELOG attribution line with an explicit correction note and synchronized `README.md`, `RUN_RECORD.md`, and `CITATION.cff` to the released 9-page PDF (140,996 bytes as deposited; 461,562-byte pdflatex candidate).
  - Narrowed "settles" and "no proper upper bound" statements in the Abstract, Introduction, Summary item 1, and Open Questions (5) to distinguish ruling out subexponential proper learning from matching upper bounds beyond trivial enumeration ($Q \le n!$ standard oracle; $\mathbb{E}[Q] \le n!/(1-p)$ strong adversary), and added a Trivial Enumeration Upper Bound remark after Theorem 3.
  - Extended Definition 1's strong-adversary variant to improper tournament queries and stated $p$-awareness explicitly (lower bounds hold even if the learner knows $p, r, m$; upper bounds know $p$, and $x$ or $d$).
  - Unified round indexing to $t \ge 1$ ($K_T = \sum_{t=1}^T E_t$, $\{Q > t\}$, $\{Q \ge t\} \in \mathcal{F}_{t-1}$) in Theorem 1's proof and inherited it in Theorem 2.
  - Added the KL-symmetry sentence to the Abstract, tightened Theorem 3's lower bound to $\max\{1, \frac{1}{4}\exp(m \cdot D_{\mathrm{KL}}(p \| 1/r))\}$, noted the later AMM version (October 12, 2026) Section 6 footnote for the antichain-chord proof, specified $d \ge 1$ and the strong-majority digraph linear extension query in Theorem 2(b), and added EZK NIPS pages (pp. 7085–7094) and EZKS arXiv v3 (2017).
  - Synchronized Version 1.0.2 and Concept DOI 10.5281/zenodo.25585333 (prev. v1.0.1: 10.5281/zenodo.25609261).

## 1.0.3 — December 25, 2026
- Post-release review updates (all verification scripts and Lean 4 file unchanged from 1.0.0):
  - Corrected the v1.0.2 deposited PDF byte-count record in `README.md`, `CHANGELOG.md`, and `RUN_RECORD.md` (`140,996` bytes as deposited via Tectonic/xdvipdfmx, SHA-256 `6c1b0bf3ab59ec8995f20d84c9259b32fd68991b40941fd0c96978121931f8d4`, vs. the `461,562`-byte pdflatex candidate).
  - Closed the adjacent-tail case $j = i - 1 \pmod{\ell}$ in Lemma 1 (`lem:chord`).
  - Added $\max\{1, \cdot\}$ to the Abstract lower bound, $n \ge \lceil 2/p \rceil$ to Theorem 3(b), tie-breaking and $T = Q - 1$ clarification to Theorem 2(a), and Open Question (8) on $p$-unknown learners.
  - Noted that Theorem 3's lower bounds also hold against the strong-adversary variant and added the median-form lower bound $Q > \lfloor \frac{1}{2}\exp(m \cdot D_{\mathrm{KL}}(p \| 1/r)) \rfloor$ with probability at least $1/2$.
  - Updated `CITATION.cff` (`type: article`, version `1.0.3`, Concept DOI `10.5281/zenodo.25585333`), PDF metadata (`pdfauthor`, topical `pdfkeywords`), and p. 1 header (`.com · .org`, `Version 1.0.3`).

## 1.0.4 — December 26, 2026
- Record reconciliation and metadata cleanup:
  - Corrected v1.0.3 deposited PDF record in `README.md` and `RUN_RECORD.md` (`142,613` bytes via Tectonic/xdvipdfmx, SHA-256 `a1a25257a11bb31ec0cdd9d939adfe280f03c65792681aeeb814d1ead801cb1e`, vs. `442,582`-byte pdflatex candidate).
  - Updated `paper/main.tex` p. 1 header (`www.transoperability.com · www.transoperability.org`, `December 26, 2026 Version 1.0.4`, Concept DOI `10.5281/zenodo.25585333`, previous version `1.0.3: 25632194`, `1.0.2: 25617406`), removed own-version DOI line and raw URL-wrapping macros, and restricted `pdfkeywords` to topical terms.
  - Updated `CITATION.cff` to version `1.0.4`, date `2026-12-26`, Concept DOI `10.5281/zenodo.25585333`.
- Minor mathematical and verifier polish:
  - Unified `\max\{1,\,\cdot\}` in Summary item 1 and Open Questions (`Settled`).
  - Added an explicit note after Theorem 3(a) that the median-form lower bound also holds against the strong-adversary variant.
  - Rejected unrecognized CLI arguments with exit code `2` (stderr usage message) in `verify_alon_moran_2608_21579.py`, `verify_alon_moran_2608_21579.c`, and `check_independent_conditional_noise.py`.
- Compiled `paper/main.pdf`: 10 pages A4, 442,797 bytes, SHA-256 `a62f310a0ef255a1fd1ad46407ef85d30796899e3db893b8556149bdb5df8866` (`pdflatex` 3 passes, 0 errors, 0 warnings, 0 overfull hboxes).
