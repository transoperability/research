# Changelog

## 1.0.1 (2026-12-26)
- Released as 1.0.1: version 1.0.0 was already published (10.5281/zenodo.25644105); this is candidate 1.0.0-rc3 under the next version number.
- Replaced the Theorem 1 upper-bound proof with the complete one-sided casualty dichotomy proof (u-casualties and v-casualties cannot both occur), and updated `verify.py`'s `constructive_lift` accordingly.
- Retitled manuscript and updated abstract to remove references to the superseded Case 1/Case 2 lifting rule.
- Merged the edge-addition stability corollary (`b_w(H+e^*) <= b_w(H) <= b_w(H+e^*) + 1`) and the `( +1, +1 )` anchor budget/horizon shift remark into this paper.
- Fixed Theorem 2: star equality restricted to `m >= 2` leaves of uniform weight `W <= m - 1` (with `m=3, W=10` counterexample `4 vs 3` added as a regression control), and pendant weight in `G_{L,W}` changed from `1000` to `2L`.
- Removed the unsupported edge-deletion sentence in Corollary 1.
- Added required citations: Lieskovsky-Sgall-Feldmann (APPROX/RANDOM 2023), Lieskovsky (ESA 2025), Abdoli Masinan et al. (arXiv:2612.02839v1), and Jung (v1.0.1, `doi:10.5281/zenodo.25079331`). Changed "Concept DOI" to "Related record: `10.5281/zenodo.25064290`".
- Added Acknowledgments, Open Questions, verbatim AI disclosure, and cleaned Page 1 house style.
- Added regression controls in `verify.py` for the 7-vertex Case 1 counterexample, the `m=3, W=10` star counterexample, `2L` pendant weights, and 50 random edge-addition pairs.

## 1.0.1 (2026-12-17)
- Initial release candidate.
