# Changelog

## 1.0.2 — 2026-12-14
- Added Corollary 1 classifying the equality cases of Theorem 1 for odd n >= 3: every length-n odd return repeats a single signed row or column rotation n times, yielding 4n signed command sequences from a fixed starting board versus 2n undirected cycles through that board and (n^2)! undirected n-cycles globally.
- Added `verification/verify_odd_girth_equality.py` independently verifying the 4n classification at n = 3 (12^3 = 1,728 sequences) and n = 5 (20^5 = 3,200,000 sequences via meet-in-the-middle).
- Updated PDF/bundle metadata with B2AGI, Transoperability, Theory of Transoperability, ToT keywords and both Transoperability homepages.

- Aligned the supporting notes and code comments with the proof scope in the paper. In particular the alternating witness gives a lower bound for the second full-board eigenvalue. The release does not assert equality.
- Clarified which commands enable assertions and where to find the integer checks.

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
