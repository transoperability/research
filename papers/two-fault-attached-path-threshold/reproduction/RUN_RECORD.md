# Run record — version 1.0.13, 24 December 2026 (post-release review)

- Patched `paper/main.tex` (Theorem 4 `r=0` edge/DP rule, Theorem 5 `j=1,r=2` lower-bound fort triple, Theorem 5 `|V\A| = r+4` count) and 4 verification scripts (`verify_seed_rigidity_dp_v109.py`, `verify_cross_fault_universality_v110.py`, `verify_cross_fault_seed_rigidity_v111.py`, `verify_all_k_sharpness.py`).
- All 4 patched scripts passed dual-mode (`python3 -I -S -B` vs `python3 -I -B -O`) byte-identically with exit code `0`.
- `r = 0` indicator weight test (`S = {0,2,3}`, `k = 3, 4`) returns `0` across all 3 DP scripts; edge `(0,1)` confirmed present in `build_gr(k, 0)`.
- `{0,1,6,p_1}` confirmed a fort disjoint from `F_even` and meeting `{7,p_1,p_2}` only in `p_1` for `k = 3, 4, 5`.
- `pdflatex` 2-pass compile of `paper/main.tex`: 22 pages, 458,054 bytes, 0 warnings, 0 overfull hboxes, 0 errors.

---

# Run record — version 1.0.11, 17 December 2026

Fresh clean-room unpack of `SELF-24866796_1.0.11-rc1.zip` into an empty folder.

| Step | Result | Details |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 20/20 OK (excludes `SHA256SUMS`) |
| `python3 -I -B verification/verify.py` | PASS | `FZF_WITNESS_REPLAY_PASS` (identical under `-O`) |
| `python3 -I -B verification/verify_k3_sharpness.py` | PASS | `K3_SHARPNESS_PASS` (identical under `-O`) |
| `python3 -I -B verification/verify_k4_sharpness.py` | PASS | `K4_SHARPNESS_PASS` (identical under `-O`) |
| `python3 -I -B verification/verify_all_k_sharpness.py` | PASS | `ALL_K_SHARPNESS_PASS` (identical under `-O`) |
| `python3 -I -B verification/verify_nonmonotone_profile_v107.py` | PASS | `NONMONOTONE_PROFILE_PASS` (identical under `-O`) |
| `python3 -I -B verification/verify_seed_rigidity_dp_v109.py` | PASS | `SEED_RIGIDITY_DP_PASS` (identical under `-O`) |
| `python3 -I -B verification/verify_cross_fault_universality_v110.py` | PASS | `CROSS_FAULT_UNIVERSALITY_PASS` (identical under `-O`) |
| `python3 -I -B verification/verify_cross_fault_seed_rigidity_v111.py` | PASS | `CROSS_FAULT_SEED_RIGIDITY_V111_PASS` (identical under `-O`) |
| `pdflatex` (3 passes) | PASS | 22 pages, 0 errors, 0 overfulls |

## Release build

- Released version: 1.0.12, https://doi.org/10.5281/zenodo.25572766
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.0.13, https://doi.org/10.5281/zenodo.25613439
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
