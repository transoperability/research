# Seat quotas and manipulation in Chamberlin-Courant approval voting

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY (`https://www.transoperability.com/`, `https://www.transoperability.org/`), ORCID `0009-0007-6512-3326`

Version: `1.0.5` | Concept DOI: `10.5281/zenodo.24749612` | Previous version (v1.0.4): `doi:10.5281/zenodo.25548192`

## Revision summary (1.0.5)

Following post-release review of `doi:10.5281/zenodo.25548192`, this revision credits Aziz et al. (2017) for JR/EJR and Sánchez-Fernández et al. (2017) for PJR in Section 2 and the bibliography, states explicitly across the abstract, Sections 1, 2, and 7, and Table 2 that the paper uses the party-approval adaptation of PJR and EJR, replaces the brief Section 6 parenthetical for a `0 -> l` quota rise (`l >= 2`) with the explicit `k > n` reservation proof via Theorem 4, makes the `f >= 1` seat-count step explicit in Proposition 6(1), aligns all preserved baseline Lean 4 check statements to past tense, and fixes the manifest filename (`SHA256SUMS`) and replay commands across `README.md` and Appendix A. Both Python verifiers, both Lean 4 files, and the four-voter witness table are preserved byte-identically from Version 1.0.4.

## Contents

- `paper/main.pdf` — compiled manuscript (version `1.0.5`, 21 pages, 393722 bytes, SHA-256 `c5217cdf15888df38320aefa5cfd4709ee9c17058e656297801fa89702ad3fc7`).
- `paper/main.tex` — LaTeX source.
- `verification/PartyApprovalCase2a.lean` — Lean 4 formalization of the Case 2a seat-transfer bound (preserved from `1.0.0`).
- `verification/PartyApprovalWPR.lean` — Lean 4 formalization of the WPR feasibility-preservation theorem and counterexample (preserved from `1.0.3`).
- `verification/mapping.md` — theorem-to-Lean mapping for `PartyApprovalWPR.lean`.
- `verification/mapping_case2a.md` — theorem-to-Lean mapping for `PartyApprovalCase2a.lean`.
- `witnesses/pjr_witness_2_4_4.json.gz` — PJR witness table for $(k,m,n)=(2,4,4)$ (preserved from `1.0.0`).
- `witnesses/verify_party_approval.py` — baseline exact-integer verifier for Theorems 2–5, Proposition 8, and Table 1 (preserved from `1.0.0`).
- `witnesses/verify_general_rep_boundaries.py` — standalone exact-integer verifier for Proposition 1 (BFG), Proposition 6 (WR/JR across all 3,984 anonymous profiles in `(2,4,4)` and `(3,3,6)` plus the 4-voter JR Case 2 witness), Proposition 7 (PJR/EJR Case 2 and Case 1 counterexamples), the 18-voter WPR split, and Theorem 5 Pareto non-dominance, with `--negative` self-test (exit code `2`) (preserved from `1.0.4`).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`.

## Replay

Run from the extracted top-level directory (`seat-quotas-ccav-1.0.5/`):

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error witnesses/verify_general_rep_boundaries.py
python3 -O -I -S -B -W error witnesses/verify_general_rep_boundaries.py
python3 -I -S -B -W error witnesses/verify_general_rep_boundaries.py --negative
python3 -I -S -B -W error witnesses/verify_party_approval.py
python3 -O -I -S -B -W error witnesses/verify_party_approval.py
```

Concept DOI (all versions): https://doi.org/10.5281/zenodo.24749612

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616790
