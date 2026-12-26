# Changelog

## 1.0.3 (2026-12-25)
- Corrected Concept DOI across page 1 (`paper/main.tex`), `README.md`, `RUN_RECORD.md`, and this changelog from `10.5281/zenodo.24887370` (the companion $n \equiv 3 \pmod 4$ paper's Concept DOI) to **`10.5281/zenodo.25301595`**, while preserving `Previous version: 10.5281/zenodo.25301596` and clearly labeling the companion $n \equiv 3$ study citation (`Concept DOI 10.5281/zenodo.24887370`).
- Softened the Hadamard existence sentence in Section 1 (before eq. (2)) to conditional phrasing regarding the Hadamard conjecture.
- Added the explicit base case $v = \mathbf{1}$ ($y_0 - y_i = m \equiv 0 \pmod 4$) in the proof of Proposition 2 and a `Remark (Normalization Invariance)` clarifying that $\max_v \|Rv\|_1$ and the bounds hold for every Hadamard core, while $y_i \equiv y_0 \pmod 4$ is stated for normalized $R$.
- Clarified Proposition 1's equality target at $m = 4$ ($n = 5$) ($\max |\det X_5| = 48 = B_5$, Table 1), added the dual homepage `https://www.transoperability.org/` to the page 1 author block, switched the Zenodo DOI display on page 1 to `\texttt`, refined `at u_i = -sgn((Rv)_i) (either sign if zero)` in the Abstract and `the equation T(v) = v` in Open Questions, and added the Orrick--Solomon (2007) citation alongside Best (1977), Schmidt--Wang (1977), and Farmakis--Kounias (1987).
- Expanded `verification/verify_bordered_hadamard_barba.py` with exhaustive fixed-point counts (`H_4: 16/16`, `H_8: 256/256`, `H_16: 51,200/65,536`), Bareiss determinant and $T(v)$ verification on the order-$16$ non-bent counterexample (`|det| = 19,327,352,832`, $\det^2/B_{17}^2 = 27/44$), and two negative controls (`neg_ctrl=2`, CLI `--negative` exiting with code 1).
- Updated `RUN_RECORD.md` with the exact `pdflatex` PDF byte count for v1.0.3 (correcting the stale byte count reported in v1.0.2).

## 1.0.2 (2026-12-23)
- Reformatted `Open Questions.` on page 3 into the four-part house block (`Settled`, `Open`, `Decisive step`, `Start here`) and added the `Acknowledgments.` section immediately before `Use of AI tools.` following post-release review.
- Addressed post-release review findings on Proposition 2 (item 3), explicitly stating that $\|Rv\|_1 = 64$ at $m = 16$ holds if and only if $R$ admits a bent vector, and adding the verified non-bent order-16 Hadamard counterexample $\bigl[\begin{smallmatrix}H_8 & H_8\\ B & -B\end{smallmatrix}\bigr]$ ($B$ obtained by permuting the columns of $H_8$ by $(6,1,4,5,3,0,2,7)$) with $\max_v\|Rv\|_1 = 56$ and zero bent vectors.
- Added prior-literature attribution in the Abstract and Section 2 to Best (1977), Schmidt--Wang (1977), and Farmakis--Kounias (1987) for maximal Hadamard excess and its link to bordered optimal designs; reframed the paper as recording self-contained proofs and exact replay.
- Refined wording in Proposition 1 (`the bound`), proof of Proposition 2 (`for i >= 1`), Section 3 verifier scope (exhaustive parity, congruence, $\ell_2$, and $\max\|Rv\|_1$; Bareiss determinants and $T(v)$ on one canonical witness per core), and Proposition 3 (renamed `z_12` to `s_12`).
- Updated `Open Questions` (item 1) to reflect the order-16 counterexample, added `https://www.transoperability.org/` alongside `https://www.transoperability.com/`, adopted the standard `Use of AI tools.` disclosure, and added `type: article` to `CITATION.cff`.
- Converted `verification/verify_bordered_hadamard_barba.py` to read-and-print only (no disk writes), added the Sylvester $H_{16}$ bent count check ($896$) and the order-16 non-bent counterexample check ($\max\|Rv\|_1 = 56$, $0$ bent vectors), and verified strict dual-mode execution (`-I -S -B -W error` / `-I -S -B -O -W error`).

## 1.0.1 (2026-12-17)
- Updated `RUN_RECORD.md` and `README.md` to record the exact **3-page** PDF output, `pdflatex` (`pdfTeX-1.40.24`) 3-pass build, and prior release `10.5281/zenodo.25301596`.
- Unified author homepage to `https://www.transoperability.com/` across `paper/main.tex`, `CITATION.cff`, and `README.md`, and corrected the 1.0.0 changelog entry to match.
- Placed `Previous version: 10.5281/zenodo.25301596` on its own line on Page 1, added `Open Questions`, noted `for Sylvester H_{16}` explicitly in Proposition 1, and added the exhaustive $m=16$ counts ($51{,}200$ fixed points, $896$ bent vectors).

## 1.0.0 (2026-12-16)
- Reconciled `s_12` (formerly `z_12`) = `(4, 4, 4, -4, -4, -4, 0, -4, -4, 0, 0, -4)^T` in Proposition 3 (`paper/main.tex`) with `witnesses/bordered_hadamard_witnesses.json`.
- Replaced internal project identifiers with Concept DOI `10.5281/zenodo.25301595` (companion $n \equiv 3$ Concept DOI `10.5281/zenodo.24887370`) and baseline DOI `10.5281/zenodo.24986514`.
- Added canonical `https://www.transoperability.com/` domain, four mandatory keywords, and `Use of AI tools.` disclosure.
- Removed `assert` and integer floor division from `verification/verify_bordered_hadamard_barba.py` for strict pure-integer AST hygiene.
