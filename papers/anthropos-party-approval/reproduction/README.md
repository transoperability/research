# Seat quotas and manipulation in Chamberlin-Courant approval voting

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/`, `https://www.transoperability.org/`), ORCID `0009-0007-6512-3326`

Version: `1.0.6` | Concept DOI: `10.5281/zenodo.24749612` | Previous version (v1.0.5): `doi:10.5281/zenodo.25616790`

## Revision summary (1.0.6)

Following post-release review of `doi:10.5281/zenodo.25616790`, this revision cites Brill and Peters (EC 2023) in Section 2 and states the exact relationship between the party-approval adaptation of PJR/EJR and their unseated-witness axioms $\mathrm{PJR}^+/\mathrm{EJR}^+$; adds Proposition 8 proving the inclusion hierarchy $\mathcal{F}_{\mathrm{EJR}}\subseteq\mathcal{F}_{\mathrm{PJR}}\subseteq\mathcal{F}_{\mathrm{PJR}^+}\subseteq\mathcal{F}_{\mathrm{JR}}$ (strict already at $(2,2,2)$) and showing that both Proposition 7 manipulations disappear under unseated-witness $\mathrm{PJR}^+/\mathrm{EJR}^+$, backed by the new exact-integer verifier `witnesses/verify_pjr_plus_bridge.py`; defines $C$ and states $C+c_y+1\le n$ explicitly in Proposition 6(1); adds the explicit score chain for the $0\to\ell\ge 2$ case and Figure 1 (the 18-voter Case 1 vs. Case 2c split) in Section 6; cites Phragmén (Brill et al., 2024) and the Method of Equal Shares (Peters and Skowron, 2020) in Section 9; adds a provenance-only warning for unverified SAT figures in Appendix A; splits the abstract and aligns the author block with `.org`; and records exact compiled PDF bytes and SHA-256 checksums across `README.md`, `RUN_RECORD.txt`, and `SHA256SUMS`. Both original Python verifiers, both Lean 4 files, and the four-voter witness table remain preserved byte-identically.

## Contents

- `paper/main.pdf` — compiled manuscript (version `1.0.6`, 23 pages, 461381 bytes, SHA-256 `71653f849d0d6e13300b6a0b69ebc702a4473e708198a3deafaa76c35b055cf4`).
- `paper/main.tex` — LaTeX source.
- `verification/PartyApprovalCase2a.lean` — Lean 4 formalization of the Case 2a seat-transfer bound (preserved from `1.0.0`).
- `verification/PartyApprovalWPR.lean` — Lean 4 formalization of the WPR feasibility-preservation theorem and counterexample (preserved from `1.0.3`).
- `verification/mapping.md` — theorem-to-Lean mapping for `PartyApprovalWPR.lean`.
- `verification/mapping_case2a.md` — theorem-to-Lean mapping for `PartyApprovalCase2a.lean`.
- `witnesses/pjr_witness_2_4_4.json.gz` — PJR witness table for $(k,m,n)=(2,4,4)$ (preserved from `1.0.0`).
- `witnesses/verify_party_approval.py` — baseline exact-integer verifier for Theorems 2–5, Proposition 10, and Table 1 (preserved from `1.0.0`).
- `witnesses/verify_general_rep_boundaries.py` — standalone exact-integer verifier for Proposition 1 (BFG), Proposition 6 (WR/JR across all 3,984 anonymous profiles in `(2,4,4)` and `(3,3,6)` plus the 4-voter JR Case 2 witness), Proposition 7 (PJR/EJR Case 2 and Case 1 counterexamples), the 18-voter WPR split, and Theorem 5 Pareto non-dominance, with `--negative` self-test (exit code `2`) (preserved from `1.0.4`).
- `witnesses/verify_pjr_plus_bridge.py` — new standalone exact-integer verifier for Proposition 8 ($\mathrm{PJR}^+/\mathrm{EJR}^+$ inclusion hierarchy across all 3,984 anonymous profiles in `(2,4,4)` and `(3,3,6)`, minimal `(2,2,2)` separation, and Proposition 7 behavior under unseated-witness $\mathrm{PJR}^+/\mathrm{EJR}^+$, with `--negative` 3/3 self-test exiting `2`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Replay

Run from the extracted top-level directory (`seat-quotas-ccav-1.0.6/`):

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error witnesses/verify_general_rep_boundaries.py
python3 -O -I -S -B -W error witnesses/verify_general_rep_boundaries.py
python3 -I -S -B -W error witnesses/verify_general_rep_boundaries.py --negative
python3 -I -S -B -W error witnesses/verify_party_approval.py
python3 -O -I -S -B -W error witnesses/verify_party_approval.py
python3 -I -S -B -W error witnesses/verify_pjr_plus_bridge.py
python3 -O -I -S -B -W error witnesses/verify_pjr_plus_bridge.py
python3 -I -S -B -W error witnesses/verify_pjr_plus_bridge.py --negative
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI (all versions): https://doi.org/10.5281/zenodo.24749612

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650287
