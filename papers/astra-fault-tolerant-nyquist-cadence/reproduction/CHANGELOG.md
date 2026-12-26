# Changelog

## 1.0.3 — 2026-12-16
- Released as 1.0.3: version 1.0.2 was already published (10.5281/zenodo.25246120); this is candidate 1.0.2-rc3 under the next version number.
- Clarified in the Abstract and Section 1 why losing one slot ($d=1$) requires only three slots on the full grid $\mathbb{Z}_{15}$ ($\{0,1,2\}$) but four slots in the restricted window $W_{15}=\{0,6,7,13\}$ (missing residue class $2\bmod 3$ forces every triple to repeat a modulo-$3$ residue, raising both integer and fractional minima to $4$).
- Separated the $W_{30}=\{0,16,21,25\}$ ($d=0$) three-prime integer--fractional gap ($m^*=3 > 2 = m^*_{\mathrm{LP}}$) as a distinct condition from the $W_{15}$ missing-class obstruction.
- Added pure-stdlib exact integer/rational verifier `verification/verify_nyquist_exact_v2.py` (dual-mode `-I -B` and `-I -B -O` identical with no CLI arguments).
- Updated metadata (`B2AGI · TRANSOPERABILITY`, `.com` before `.org`, all 4 common keywords in `pdfkeywords`, visible `Keywords:`, `pdftitle`, `CITATION.cff`, and single Zenodo DOI placeholder under the title).

## 1.0.1 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
