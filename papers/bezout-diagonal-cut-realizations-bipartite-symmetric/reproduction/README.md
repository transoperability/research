# Bezout Diagonal Cut Realizations of Bipartite-Symmetric Lorentzian Matrices (Version 1.0.5)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Official URLs:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
- **Version:** `1.0.5` (`December 2026`)
- **Previous Version:** `doi:10.5281/zenodo.25574242` (v1.0.4; concept DOI: `doi:10.5281/zenodo.25404542`)

## Bundle Contents

All 8 tracked files in `bipartite_lorentzian_dcut_1.0.5/` are listed in `SHA256SUMS.txt` (which excludes itself):

| File | Role | Size (bytes) |
| --- | --- | ---: |
| `bipartite_lorentzian_dcut_1.0.5.pdf` | Compiled 11-page A4 manuscript | 450,964 |
| `bipartite-lorentzian-dcut.tex` | LaTeX source (`pdflatex`, 0 warnings) | 42,553 |
| `verify_bipartite_dcut.py` | Pure-rational stdlib verifier with `--negative` control (unchanged from v1.0.4) | 14,857 |
| `RUN_RECORD.md` | Exact verification and build record | 2,365 |
| `CHANGELOG.md` | Revision history through Version 1.0.5 | 2,275 |
| `CITATION.cff` | Machine-readable citation metadata (concept DOI `10.5281/zenodo.25404542`) | 717 |
| `LICENSE` | CC-BY-4.0 / MIT license text | 1,072 |
| `README.md` | Package overview and reproduction instructions | (this file) |
| `SHA256SUMS.txt` | SHA-256 manifest for the 8 tracked bundle files | (manifest) |

## Verification & Reproduction

Run from inside the unpacked `bipartite_lorentzian_dcut_1.0.5/` directory:

```bash
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error verify_bipartite_dcut.py > run_normal.txt
python3 -O -I -S -B -W error verify_bipartite_dcut.py > run_opt.txt
cmp run_normal.txt run_opt.txt
python3 -I -S -B -W error verify_bipartite_dcut.py --negative
```

Expected outcomes:
- `sha256sum -c SHA256SUMS.txt` reports `OK` for all 8 tracked files.
- Normal and `-O` verifier runs exit `0` with empty `stderr` and byte-identical `stdout` (SHA-256 `8d3651786069f83bccca8149aba0303315a8c342f2df132b30c030469851310a`, payload `VERIFICATION_SHA256=49c427854e490cceea788313f03e76e0cc6b69545fa4d64c6b37a3f1ab0c61db`, `"status": "PASS"`).
- `--negative` exits with code `2` (`NEGATIVE_CONTROL_EXPECTED_FAIL: rigidity and moment-range violations rejected (exit 2)`).

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649283
