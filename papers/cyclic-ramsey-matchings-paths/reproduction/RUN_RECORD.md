# Run Record (1.0.4)

- Date: 2026-12-23 KST
- Python version tested: CPython 3.11.2
- `python3 -I -S -B -W error verification/verify_cyclic_ramsey_nm_mp_20261203.py` -> PASS (exit 0, stderr empty)
- `python3 -I -S -B -O -W error verification/verify_cyclic_ramsey_nm_mp_20261203.py` -> PASS (exit 0, stderr empty, diff=0)
  Output: `VERIFIED_MATHEMATICA_CYCLIC_RAMSEY_NM_MP checks=182 fails=0 k2_l3_6=4_5_6_7 l3_k1_3=3_4_7`
- `python3 -I -S -B -W error verification/verify_cyclic_ramsey_nm_mp_v2.py` -> PASS (exit 0, stderr empty)
- `python3 -I -S -B -O -W error verification/verify_cyclic_ramsey_nm_mp_v2.py` -> PASS (exit 0, stderr empty, diff=0)
  Output: `VERIFIED_MATHEMATICA_CYCLIC_RAMSEY_NM_MP_V2 checks=74 fails=0 star_subsets_N4_12=153 k2_l3_7=4_5_6_7_8 l3_k1_3=3_4_7`
- `pdflatex` (3-pass on `paper/main.tex`) -> zero warnings, zero overfull boxes on final pass.
- Note: `CyclicRamseyNmMp.lean` unchanged from v1.0.1; Lean 4.35.0 not executed in this VM.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25548745
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
