# Changelog

## 1.0.5

- The encoding audit now uses only the Python standard library.
- `replay.py` runs the Python checks itself; for Lean, VeriPB and DRAT it checks hashes, unpacks the proof and prints the external command.
- The large DRAT proof for the forced edge at budget 16 is unchanged; the paper and README now point to version 1.0.3 (https://doi.org/10.5281/zenodo.25141118), where it is published.
- The mathematics and certificates are unchanged from this version's reviewed candidate.

## 1.0.4-rc1

- Revised attribution, prior-work comparison, and novelty wording in the abstract, Section 1, Section 7, and bibliography to cite the earlier 11 October 2026 GPT-6 Astra research project manuscript on Q6 local 1-identifying codes (`M^L(6) = 14`) and distinguish the 13 October 2026 Exact Hypercube Codes Project draft on Q7 (`M^L(7) = 24`).
- Fixed an overfull line in Section 3 (`main.tex`). Existing proofs, Lean witness checks, Python scripts, and DRAT/PB certificates are unchanged.

## 1.0.3

- Added the parity argument in Section 4 and updated the abstract and bundle metadata. Existing proofs, code, and external certificate references are retained.

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-11-27
- Author affiliation and discovery keywords updated. Mathematical statements and evidence unchanged.
- Carries forward the Kéri (MTNS 2010, Example 1) attribution and the explicit bitwise XOR map.

## 1.0.0 — 2026-11-27
- First public release.
