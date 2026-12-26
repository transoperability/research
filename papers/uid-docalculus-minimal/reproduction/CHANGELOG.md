# Changelog

## 1.0.3 — 2026-12-15
- Added Proposition 2 characterizing the exact continuous fiber of strictly positive compatible models at fixed supplied marginals: for uniform binary interior law C_{xz} = 1/4, the full open square b = (t, 1-t), a = (s, 1-s), 0 < t, s < 1 shares all three uniform supplied marginals and target P(W=1, T=1) = 1/4; for any strictly positive finite interior matrix C with binary leaves under the graph factorization with independent leaf mechanisms, the exact fiber is the Cartesian product ((b_0 + ker(C^T)) ∩ (0,1)^{|X|}) × ((a_0 + ker(C)) ∩ (0,1)^{|Z|}).
- Added explicit assumptions for independent leaf variation, a remark on multi-state leaves (|W| >= 3) and coupled-leaf breakdown when W _|_ T | (X, Z) fails, and a dedicated remark separating the fiber characterization from Theorem 2, Proposition 1, and Theorem 3 of Kivva, Novik, and Kiyavash (arXiv:2611.08916v1).
- Added standalone exact-rational verifier `verification/verify_continuous_family.py` (pure Python standard library, no floats, no `assert` statements; identical under `-I -B` and `-I -B -O`).
- Updated author metadata, websites, and keywords; removed the stale reference to a non-existent `.pyc` file in `README.md` and Appendix A. Existing `verification/verify_uid_minimal.py`, `certificates/uid_minimal_proof.md`, and `witnesses/uid_minimal_witnesses.json` are preserved verbatim.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
