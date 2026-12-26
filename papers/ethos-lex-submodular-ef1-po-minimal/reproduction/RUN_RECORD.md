# Run record — version 1.0.3, 16 December 2026

Fresh unpack verification of `ethos-lex-submodular-ef1-po-minimal-1.0.3.zip` into an empty directory.

| Step | Result | Details |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 36/36 OK; file set matches `SHA256SUMS` exactly |
| `python3 -I -B verification/verify_ties_and_goods.py` | PASS | `ALL TIES AND GOODS-COUNT CHECKS PASSED (-O IMMUNE): checks=17/17 m1_sep=(2,2,1) m2_strict_sep=(2,2,1) m6_123_card=(20,17,17) m7_34_card=(56,38,34) m8_35_inj=(70,0,0)` |
| `python3 -I -B -O verification/verify_ties_and_goods.py` | PASS | Identical output under `-O` |
| `python3 -I -B verification/verify_submod_ef1_po.py` | PASS | `ALL SUBMODULAR EF1+PO CHECKS PASSED (-O IMMUNE): witnesses=4/4(m6_123_EF1=23,surv_under_wPO=17) farkas_refutations=13/13 total_exact_duals=2064` |
| `python3 -I -B -O verification/verify_submod_ef1_po.py` | PASS | Identical output under `-O` |
| `drat-trim` on `certificates/*.cnf` & `*.drat` | NOT RUN (tool absent) | `drat-trim` is not installed in the build environment; all 26 `.cnf`/`.drat` files are preserved byte-identical to v1.0.2 (`doi:10.5281/zenodo.24978149`) |
| `pdflatex` (3 passes) `paper/main.tex` | PASS | 0 warnings, 0 overfull/underfull hboxes, 16 pages; `pdfinfo` Title/Author/Keywords verified |

## 1.0.4 Verification Replay (December 23, 2026)

- `python3 -I -B -W error verification/verify_submod_ef1_po.py` and `-O -W error` (identical output, exit 0):
  `ALL SUBMODULAR EF1+PO CHECKS PASSED (-O IMMUNE): witnesses=4/4(m6_123_EF1=23,surv_under_wPO=17) farkas_refutations=13/13 total_exact_duals=2064`
- `python3 -I -B -W error verification/verify_ties_and_goods.py` and `-O -W error` (identical output, exit 0):
  `ALL TIES AND GOODS-COUNT CHECKS PASSED (-O IMMUNE): checks=17/17 m1_sep=(2,2,1) m2_strict_sep=(2,2,1) m6_123_card=(20,17,17) m7_34_card=(56,38,34) m8_35_inj=(70,0,0)`

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25615505
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
