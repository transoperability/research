# Verification and Build Run Record (Version 1.0.5)

- **Python Version:** `3.11.2` (standard library only)
- **PDF File:** `submodular-ef1-po-six-goods-1.0.5.pdf` (archive `paper/main.pdf`, 411240 bytes, 12 pages)
- **PDF CreationDate:** `Fri Dec 25 04:30:20 2026 UTC`
- **PDF SHA-256:** `81618f9e32314775e75be45c6885819af04a85b8658dcfe95bc692d664a8574e`
- **LaTeX Build:** 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (0 warnings, 0 overfull/underfull boxes)

## Dual-Mode Replay (`-I -S -B -W error` vs `-O -I -S -B -W error`)

### `verification/verify_ties_and_goods.py`
- `python3 -I -S -B -W error verification/verify_ties_and_goods.py`: exit `0`, stdout SHA-256 `2600ea43cec4a66e22d095a3ba154e1280141c74b2d6f6e0b989da03981d7ffb`
- `python3 -O -I -S -B -W error verification/verify_ties_and_goods.py`: exit `0`, byte-identical stdout (`diff` = 0 bytes)
- Summary line: `ALL TIES AND GOODS-COUNT CHECKS PASSED (-O IMMUNE): checks=19/19 m1_sep=(2,2,1) m2_strict_sep=(2,2,1) m3_strict_ext=PASS m6_123_card=(20,17,17) m7_34_card=(56,38,34) m8_35_inj=(70,0,0) m9_ext_inj=(140,0,0)`
- `--negative`: exit `1` (expected `1`, FAIL)
- `--mutate` (`1`): all exited `1` (expected `1`, FAIL)
- `--bogus`: exit `2` (non-zero CLI rejection)

### `verification/verify_submod_ef1_po.py`
- `python3 -I -S -B -W error verification/verify_submod_ef1_po.py`: exit `0`, stdout SHA-256 `f2822b55551cc6364986c455f97e592f826344ca24287c532339ea469e811492`
- `python3 -O -I -S -B -W error verification/verify_submod_ef1_po.py`: exit `0`, byte-identical stdout (`diff` = 0 bytes)
- Summary line: `ALL SUBMODULAR EF1+PO CHECKS PASSED (-O IMMUNE): witnesses=4/4(m6_123_EF1=23,surv_under_wPO=17) farkas_refutations=13/13 total_exact_duals=2064`
- `--negative`: exit `1` (expected `1`, FAIL)
- `--mutate` (`1, 2`): all exited `1` (expected `1`, FAIL)
- `--bogus`: exit `2` (non-zero CLI rejection)

## Optional DRAT Trace Replay
- `drat-trim` is not installed in the release build VM; all 13 `.cnf` and `.drat` files are archived verbatim with full DIMACS clause-and-terminator agreement and all 2,064 exact rational Farkas duals re-verified locally.

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25650193
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
