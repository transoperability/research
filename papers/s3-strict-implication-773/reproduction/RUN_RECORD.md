# Run record — version 1.0.9, 25 December 2026

Replayed from a clean-room copy of the 1.0.9 release candidate archive (Python 3.11, `pdflatex`). Execution times are environment-dependent; expect minutes on a shared VM.

| Step | Result | Time (s) | Evidence |
| --- | --- | --- | --- |
| SHA-256 manifest | PASS | <0.1 | All archive files verified (18/18 OK) |
| Lean 4.35.0 (`1.0.2` unchanged) | PRIOR PASS | 44.3 | `proof_files/S3OneVarSeparation.lean` byte-identical to `1.0.2` (not re-run in sandbox without `lean`) |
| `python3 -I -B verification/verify_s3_onevar_v1.py` | PASS | 1.63 | `S3_ONEVAR_ALL_VERIFIED s4=9 ks_le8=517 order9_si_stored=0 n10_si=1 new_lb=773 fibers=261+256*(0,3) split_80_3=(0,3) neg_ctrl=1/1` (0-byte `-O` diff, 1.93s) |
| `python3 -I -B verification/verify_order9_exclusion.py` | PASS | 30.17 | `ORDER9_EXCLUSION_VERIFIED posets_m8=2045 hilberts_m8=4128 non_s4_le8=8(+1_I_lt_g) order9_non_s4=0 neg_ctrl=1/1` (0-byte `-O` diff) |
| `python3 -I -B verification/verify_s3_structure_104.py` | PASS | 1.06 | `S3_STRUCTURE_104_VERIFIED row_g=7 col_g=16 s4_P=[1,4,4,8,18,32,64,128,258] s4_Q=[1,4,4,8,18,32,64,128,514] i_s4_singletons=[9,26] unique_ext_HB=1 neg_ctrl=2/2` |
| `python3 -I -B verification/verify_s3_structure_105.py` | PASS | 5.01 | `S3_STRUCTURE_105_VERIFIED N8=517 N9=773 cube_P=256+2 cube_Q=512+2 col_g_proj=16 neg_ctrl=2/2` |
| `python3 -I -B verification/verify_s3_structure_106.py` | PASS | 10.81 | `S3_STRUCTURE_106_VERIFIED Q_cube=769+4 P_cube=513+4 isotone_H_S4=1 Q_mu_A7=765 P_mu_A7=509 non_A7_drop_match=8/8 neg_ctrl=2/2` |
| `python3 -I -B verification/verify_s3_structure_107.py` | PASS | 4.48 | `S3_STRUCTURE_107_VERIFIED coatoms_Q=9 coatoms_P=8 mins_Q=2 img_pow2=8 img_pow2_p1=765 max_img=512 neg_ctrl=2/2` |
| `python3 -I -B verification/verify_s3_structure_108.py` | PASS | 6.04 | `S3_STRUCTURE_108_VERIFIED end_Q=773 end_P=517 aut_Q=1 aut_P=1 max_depth=10 first_sep_depth=8 d8_split=24 d9_split=132 d10_split=100 neg_ctrl=2/2` |
| `pdflatex` (3 passes) | PASS | <3.0 | 20 pages, zero warnings, zero overfulls, min right margin 134.51 pt |

## Prior verification (1.0.8)

- Released version 1.0.8 (17 December 2026), https://doi.org/10.5281/zenodo.25625415, concept record https://doi.org/10.5281/zenodo.24706033.
- 2026-12-25 portability patch removed `import runpy` from `verify_s3_structure_105..108.py`; all 7 Python scripts passed under `-I -B` and `-I -B -O`.

## Release build

- Released version: 1.0.9, https://doi.org/10.5281/zenodo.25638007
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
