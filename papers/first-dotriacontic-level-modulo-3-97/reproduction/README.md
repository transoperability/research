# MOD19088056323407827075424486287615602692670648963-DOTRIACONTIC

Exact 3-adic certification of the first dotriacontic level ($m \le 32$) modulo
$3^{97} = 19088056323407827075424486287615602692670648963$ ($M_D = 3^{94}$).

## Author
Henry Chan Jung
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (version 1.0.1)
- `paper/main.pdf` — compiled 4-page A4 PDF (307,748 bytes)
- `paper/generate_fig.py` — figure generator (`pathlib.Path` only)
- `paper/fig1_dotriacontic_3p97.pdf` — four-panel vector figure
- `verification/verify_mod19088056323407827075424486287615602692670648963_dotriacontic.py` — standalone exact verifier (77 checks + `--mutate {1,2,3}` negative controls)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod19088056323407827075424486287615602692670648963_dotriacontic.py
python3 -I -B -O verification/verify_mod19088056323407827075424486287615602692670648963_dotriacontic.py
python3 -I -B verification/verify_mod19088056323407827075424486287615602692670648963_dotriacontic.py --mutate 1
```
Expected: `PASSED=77 FAILED=0`, `VERIFY_STATUS=PASS` (stdout SHA-256 `e9eb618e10c7fe6697cfe95f6a69ec243157997873f82c03c5414d8aa3694366`, byte-identical across `-I -B` and `-I -B -O`). Each `--mutate {1,2,3}` exits `1` (`PASSED=76 FAILED=1`); invalid arguments exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540646

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618716
