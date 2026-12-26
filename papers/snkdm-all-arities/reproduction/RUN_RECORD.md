# Run Record

## Environment & Commands

- Date: 2026-12-25
- Version: 1.0.1
- Verifier: `verify_snkdm_all_arities.py` (stdlib `sys` only; `floats=0`, `asserts=0`, `trys=0`, `divs=0`)
- Standard mode: `python3 -I -S -B -W error verify_snkdm_all_arities.py` -> exit `0`, empty stderr
- Optimized mode: `python3 -I -S -B -O -W error verify_snkdm_all_arities.py` -> exit `0`, empty stderr, byte-identical stdout
- Negative controls:
  - `--negative 1` -> exit `1` (`CHECK_FAILED: spurious == 0 for d=5`)
  - `--negative 2` -> exit `1` (`CHECK_FAILED: A3 private h != 0`)
  - `--negative 3` -> exit `1` (`CHECK_FAILED: A2 filler sigma sum == 0`)
- Stdout SHA-256: `1c0a61e2a52b5077f37e837a843fa7f8b801e987365e5b1f62ca7ad2a737db07`

Note: updating $\delta_i$ from $|h(s_{c_i,i})|+1$ to $|h(s_{c_i,i})|+|h(s_{c_i,i+r})|+1$ leaves the stdout digest unchanged on $d = 3\text{--}11$ because the spanning-tree flow assigns $h(s_{c_i,i+r}) = 0$ on non-tree rung edges; the strengthened formula closes the proof for arbitrary initializations.

## Verifier Output

```text
SUITE_A_ARITIES_VERIFIED=9
SUITE_A_TOTAL_FILLERS=1053
SUITE_A_FNV1A_64=b1166393ac736d66
SUITE_B_MOD_RANK_ARITIES=3,4,5,7
SUITE_B_MULTISETS_COUNT_FORMULA=985975
SUITE_B_FNV1A_64=49bafd9c1f838252
SUITE_C_SN5DM_CATALOGUE_SIZE=370
SUITE_C_SN5DM_FORCED_TARGET=24923
SUITE_C_FNV1A_64=dde82dab54cd50b6
TOTAL_FNV1A_64=b8f32c17136bb5eb
STATUS=PASS_ALL
```

## PDF Build

- `pdflatex` (3 passes) on `snkdm-all-arities-1.0.1.tex` -> `Jung_2026_snkdm-all-arities-1.0.1.pdf` (11 pages, A4, exit `0`, zero overfull hbox, zero undefined references).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25617419
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
