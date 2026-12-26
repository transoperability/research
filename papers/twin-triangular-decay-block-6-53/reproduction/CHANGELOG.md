# Changelog

## 1.0.3 (2026-12-25)

Prose, figure-caption, metadata, and verifier-guard fixes following post-release review.

- **Abstract & scope alignment**: Clarified that each of the 52 jump pairs is certified at window endpoints and three sampled probe points (with next-gap clearance at three probe points), and that maximality as $k^*(m)$ over $6 \le m \le 1173$ is Conjecture 1. Aligned Theorem 1 proof wording to match `verify_h150.py`.
- **Figure 1 caption**: Corrected panel (a) description so that the eight markers/numbers `(1, 2, 4, 3, 2, 3, 3, 4)` under `o = 16, 20, 24, 29, 34, 39, 44, 49` are accurately identified as trough widths `L_res` and arrows as forward jumps `(+6, +6, +7, +8, +10, +10, +11, +10)`, noting `o = 9, 12` are not marked.
- **Definitions & context**: Defined `g_c(a)`, `f_{d,c}(a)`, `L_pre(o)`, and `L_res(o)` explicitly in Section 1; added Hausdorff complete-monotonicity context and Zenodo DOI for `self_h148` (`10.5281/zenodo.25547283`).
- **Concept DOI & metadata**: Aligned Concept DOI to `10.5281/zenodo.25477955` across `main.tex` and `README.md`; listed `www.transoperability.org` beside `www.transoperability.com` on page 1; cleaned `pdfkeywords`; updated `CITATION.cff` (`version: "1.0.3"`, placeholder DOI `10.5281/zenodo.25616199`, `license: "CC-BY-4.0"`, omitted `date-released`); replaced `adjustbox` with `graphicx` `\resizebox`.
- **Verifier (`verify_h150.py`)**: Updated Check 5 to test all 10 cycle-head troughs (`o in {9, 12, 16, 20, 24, 29, 34, 39, 44, 49}`) and exact equivalence `L_res <= 4`; added `--negative` control (`A(1173, 2388, 2633) > 0`, exit `2`) and unknown-argument guard (exit `1`).

## 1.0.2 (2026-12-22)

Prose and enumeration fixes following post-release review; `fig1_h150.png` and `verify_h150.py` are unchanged from v1.0.0/v1.0.1.

- **Theorem 3 & Figure 1 caption**: Corrected the cycle-head trough count from eight to ten (`o in {9, 12, 16, 20, 24, 29, 34, 39, 44, 49}`, exactly the tail offsets with `L_res(o) <= 4`), with widths `(3, 4, 1, 2, 4, 3, 2, 3, 3, 4)` and forward jumps `(+3, +2, +6, +6, +7, +8, +10, +10, +11, +10)`. Noted in the caption that the figure labels the eight jumps from `o = 16` onward directly on the curve.
- **Abstract**: Narrowed the opening sentence so that certification covers the `105` evaluated orders (`52` jump pairs plus `(6, 2)`) and explicitly states that the interpolating pattern across `6 <= m <= 1173` (`53` plateaus) is Conjecture 1 and is not certified here.
- **Conjecture 2**: Clarified that `L_res(54) > 4` implies block 6 has period *at least* `145` (exactly `145` also requires a trough at `o = 55`).
- **Open Questions & Metadata**: Restructured `Open Questions` into `Settled.`, `Open.`, `Decisive step.`, and `Start here.`; labeled the Concept DOI (`10.5281/zenodo.24763403`) and previous versions (`v1.0.1`, `v1.0.0`); omitted `date-released` in `CITATION.cff`.

## 1.0.1 (2026-12-22)

Prose and scope refinements following post-release review; `fig1_h150.png` and `verify_h150.py` are unchanged from 1.0.0.

- Narrowed Theorem 1 and the Abstract to the 52 certified jump-transition pairs `(m_j - 1, m_j)` plus starting boundary `(6, 2)` (105 orders total; 3 probe points per window, full `[8, 16]` at `(6, 2)`).
- Added Conjecture 1 for intermediate non-jump orders and maximality over `k > k*(m)` / interior `c`, explicitly noting that `verify_h150.py` does not evaluate intermediate orders.
- Aligned Table 2 check scopes with the exact checks executed by `verify_h150.py`.
- Relabeled Corollary 1 as Conjecture 2 (conditional on the empirical sign rule and trough threshold `L_res <= 4`).
- Clarified block notation `73 -> 97^3 -> 121^5`, labeled Theorem 3's `43/43` sign biconditional as an observed finite relation, and unified incoming/outgoing step notes on rows 46, 47, 51, and 52 of Table 1.
- Adjusted vertical spacing above the Abstract on page 1 so the Zenodo record line never overlaps the Abstract heading.
- Updated version metadata to 1.0.1 (`2026-12-22`, `doi:10.5281/zenodo.25477956`).

## 1.0.0 (2026-12-21)

- Initial release.
