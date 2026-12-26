# Run Record — v1.0.1 (2026-12-25)

- Verifier: `verification/verify_mod30432527221704537086371993251530170531786747066637049_hexatriacontic.py`
- Modes: `python3 -I -B` and `python3 -I -B -O`
- Result: `PASSED=82 FAILED=0`, `VERIFY_STATUS=PASS`, exit code `0`, stderr `0` bytes, diff `0` bytes
- stdout SHA-256: `1109c6367ca327aedc43b1cf2ae021685cbd1a92ad6c7b1f15022d4751224067`
- Negative controls:
  - `--mutate 1`: exit `1`, `PASSED=81 FAILED=1` (`FAIL: T_110`)
  - `--mutate 2`: exit `1`, `PASSED=80 FAILED=2` (`FAIL: Q3_36_exact_entries`, `FAIL: Q3_36_shift27_doubling`)
  - `--mutate 3`: exit `1`, `PASSED=81 FAILED=1` (`FAIL: B23_defect_v3_114_lead2`)
- Invalid CLI rejection:
  - `--mutate 99`: exit `2`
  - `--mutate x`: exit `2`
  - `--bogus`: exit `2`
- Figure generation: `paper/generate_fig.py` (`pathlib` only, zero `os` import) regenerated `paper/fig1_hexatriacontic_3p110.pdf`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618730
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
