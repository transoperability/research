# Changelog

## 1.0.4 — post-release review
- Corrected Section 1 on `W30`: two-prime periods can have an integer--fractional gap (`m* > m*_LP`, e.g., `m*_LP = 3/2 < 2 = m*` on `{0,1,2}` and on `Z_15` at `d = 0`); what cannot occur for two primes is a gap that survives rounding up (`m* > ceil(m*_LP)`).
- Updated Appendix A.1--A.4 so the archive file list matches the shipped archive (removing references to three unarchived files and noting in A.4 that the dated prediction document is not included).
- Added pure-stdlib exact rational verifier `verification/verify_nyquist_revision_v3.py` (dual-mode `-I -B -W error` and `-O -W error` identical).
- Labeled the pending Zenodo DOI placeholder on page 1 alongside the previous public version (1.0.3, `doi:10.5281/zenodo.25278532`) and Concept DOI (`doi:10.5281/zenodo.24706781`).

## 1.0.3 — 2026-12-16
- Released as 1.0.3: version 1.0.2 was already published (10.5281/zenodo.25246120).
- Clarified in the Abstract and Section 1 why losing one slot ($d=1$) requires only three slots on the full grid $\mathbb{Z}_{15}$ ($\{0,1,2\}$) but four slots in the restricted window $W_{15}=\{0,6,7,13\}$ (missing residue class $2\bmod 3$ forces every triple to repeat a modulo-$3$ residue, raising both integer and fractional minima to $4$).
- Separated the $W_{30}=\{0,16,21,25\}$ ($d=0$) three-prime integer--fractional gap ($m^*=3 > 2 = m^*_{\mathrm{LP}}$) as a distinct condition from the $W_{15}$ missing-class obstruction.
- Added pure-stdlib exact integer/rational verifier `verification/verify_nyquist_exact_v2.py` (dual-mode `-I -B` and `-I -B -O` identical with no CLI arguments).

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
