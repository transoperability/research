# Changelog

## 1.0.3 — 2026-12-13
- Added Section 4 comparing why 16 calls suffice across all ten seven-vertex caterpillar classes (non-Hamiltonian consecutive-incident spanning edge orderings, interior 3-call pendant bridges, edge-order multiplicities, and $M_2$/$R_2$ invariance) in contrast to the path results of companion studies (`doi:10.5281/zenodo.24977798` and `doi:10.5281/zenodo.24977858`), while explicitly leaving minimality open.
- Upgraded `verification/verify_tree7_all11.py` to a pure-integer (`floats=0`, `asserts=0`, `divs=0`) dual-mode verifier with root-or-local witness path resolution, $M_2$/$R_2$ replay, and exhaustive $6!=720$ consecutive-incident edge-order verification across all 11 trees.
- Aligned `paper/main.tex` metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`, visible `Keywords.`, `transoperability.com` / `transoperability.org`).

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
