# Simultaneous optimality of descending cyclic suffixes for deletion-ball intersections

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.3` (December 2026; base published record [doi:10.5281/zenodo.24977227](https://doi.org/10.5281/zenodo.24977227) `v1.0.2`)
- **Keywords:** sequence reconstruction, deletion channels, Levenshtein distance, common subsequences, B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents

- `paper/main.pdf`, `paper/main.tex` — manuscript proving simultaneous optimality of the descending cyclic suffix for fixed prefixes `(01201, 10210)` across all `q >= 4`, `m >= 1`, and `0 <= t <= 5 + m` (Theorem 1), the comparison with the global maximum of Wang, Li, and Fu (arXiv:2609.16837) at large lengths, and the finite tables and ternary boundary results.
- `verification/verify_common_suffix_optimality.py` — independent pure-stdlib exact-integer verifier (zero floats, zero asserts, built-in AST self-audit) checking all 5,269 suffixes of lengths `1..5` for `q in {4, 5}`, the `q = 4, m = 1` uniqueness regression, `m >= q - 1` tie multiplicities, `q = 4` gain formulas (`t <= 7`, `n <= 79`), and `q = 5` counts at `n = 10, 12`.
- `verification/verify_vita_seq_recon_v1.py` — baseline witness and short-length exhaustive verifier.
- `verification/verify_wlf_boundary.py` — ternary boundary verifier (`N_3(7, 2, 4) = 21`).
- `verification/verify_wlf_orbits.py` — extremal orbit classifier at `(n, t) = (7, 4)`.
- `verification/mapping_vita_seq_recon.md` — mapping between arithmetic Lean declarations and paper statements.
- `proof_files/SeqReconRefutation.lean` — Lean 4 arithmetic file (unchanged from `v1.0.2`; checked with Lean 4.35.0).
- `proof_files/vita_seq_recon_proof.md` — baseline proof notes.
- `witnesses/vita_seq_recon_witnesses.json`, `witnesses/wlf_boundary_witness.json` — witness data.
- `SHA256SUMS`, `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff` — integrity manifest and release metadata.

## Replay

Run from this directory:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_common_suffix_optimality.py
python3 -I -B verification/verify_vita_seq_recon_v1.py
python3 -I -B verification/verify_wlf_boundary.py
python3 -I -B verification/verify_wlf_orbits.py
# Optional (requires Lean 4):
lean proof_files/SeqReconRefutation.lean
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25640318
