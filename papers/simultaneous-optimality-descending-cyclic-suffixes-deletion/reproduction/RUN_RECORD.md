# Run record - version 1.0.3

| Command | Result |
| --- | --- |
| `python3 -I -B verification/verify_common_suffix_optimality.py` | `COMMON_SUFFIX_OPT_PASS q4_exh=1364 q5_exh=3905 total_exh=5269 q4_m1_unique=OK q4_t0_7_n6_79=OK q5_n10_12=OK ties_q4=2 ties_q5=4 sequel_n12_t6=513<518 ast_exact_int=OK` |
| `python3 -I -B verification/verify_vita_seq_recon_v1.py` | `VITA_SEQ_RECON_PASS q3_ctrl=3 q4_exh=5..7 q4_wit=54 q5_wit=6` |
| `python3 -I -B verification/verify_wlf_boundary.py` | `PASS WLF_BOUNDARY_21`, `WLF_BOUNDARY_PASS` |
| `python3 -I -B verification/verify_wlf_orbits.py` | `PASS WLF_7_4_ORBITS: 30-word prefilter, max=21, 15 extremal pairs in 3 orbits (3,6,6)` |
| `lean proof_files/SeqReconRefutation.lean` | no errors (Lean 4.35.0) |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25640318
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
