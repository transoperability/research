# Verification Run Record

- **Version:** `1.0.0` (2026-12-26)
- **Verifier:** `verification/verify_exc3_threshold.py` (SHA-256 `fc69ff4a9b0ca7c1af1ea90225731a98e90ee33cb8daf8007bcf31136acb2b40`; Python 3.9+ / 3.12+ standard library only: `fractions`, `math`, `sys`; read-only, zero floats, zero assertions, zero `eval`/`exec`, zero file writes).
- **Dual-mode verification:** `python3 -I -B` vs `python3 -I -B -O` -> `RC1=0`, `RC2=0`, `DIFF=0`, `EDIFF=0`, `stderr=0B`.
- **Checks passed:** `314/314`
- **Stdout SHA-256:** `d0d64ebb31ebdbc2a205bbed50f23873e9c61197a420739d884001f950eda628`
- **Key certified outputs:**
  - `T3_HITS_1_1500: [14, 95, 257, 338, 743, 824, 986, 1067]`
  - `T4_HITS_1_1500: [41, 284, 770, 1013]`
  - `EXC_LE3_COUNT_0_999: 820`
  - `EXC3_BLOCKS_0_999: 69`
  - `EXC3_NONZERO_B_0_999: [14, 95, 257]`
  - `M14_Y_MOD81: [27, 54, 27]`
  - `M95_Y_MOD81: [54, 27, 54]`
  - `M257_Y_MOD81: [54, 27, 54]`
  - `M338_Y_MOD81: [27, 54, 27]`
  - `MIN_COUNTEREXAMPLE_K: 123`
- **Scope note:** `verify_exc3_threshold.py` assumes equation (1) (imported from our earlier mod-81 note) and does not re-derive `y(sigma)` from the defining curve.
- **PDF build:** `pdflatex` (3 passes), 3 pages A4, `338,533` bytes, `overfull=0`, `underfull=0`, `undef=0`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25643880
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
