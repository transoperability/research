# Changelog

## 1.0.3 — 2026-12-14
- Corrected attribution of the 21-vertex empty-core instance in the Abstract, Introduction, Acknowledgements, and Bibliography to Csáji, Király, and Mészáros-Karkus (`arXiv:2409.01452`, Example 27; communicated by Zsuzsanna Jankó), noting its reproduction and 1-donor stabilization by Csáji and Nguyen (`arXiv:2602.10725v1` Example 2.1 / Figure 1, and `arXiv:2602.10725v2` Example 1 / Figure 1).
- Added direct comparison between `arXiv:2602.10725v1` (Example 2.1, Theorem 3.1) and `arXiv:2602.10725v2` (Example 1, Theorem 1 for $\Delta=2$), and verified unit/assumption equivalence between `|V|/18 - 3` and `2|V|/21 - 2` (slope gain `+5/126`, multiplicative factor `12/7`).
- Added `check_literature_comparison()` to `verification/verify.py` (integer-only check across `|V| = 378k`, `k=1..10`).

## 1.0.2 — 2026-12-14
- Framed the opening around the three-hospital and altruistic-donor kidney exchange model of Csáji and Nguyen.
- Clarified the weak-core blocking definition (strict improvement for all coalition members without external donors) and explicitly stated the units and model scope of the `2/21` donor-to-pair ratio.
- Explained the `(2/7, 5/7)` dual weight balance in Theorem 2 and added Remark 1 connecting the `(1,1,1)^a + sym(2,1,0)` boundary family to `verify.py`.
- Standardized falsification check labels in `verification/verify.py` under reader-facing `counterchecks` terminology.
- Added common metadata keywords (`B2AGI, Transoperability, Theory of Transoperability, ToT`), PDF metadata, and homepages (`www.transoperability.com`, `transoperability.org`).
