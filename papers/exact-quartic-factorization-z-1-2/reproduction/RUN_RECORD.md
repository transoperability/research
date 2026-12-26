# Verification Run Record

- **Script:** `verification/verify_hensel_half.py` (Python 3.9+, stdlib only: `fractions`, `sys`)
- **AST hygiene:** CLEAN (zero floats, zero asserts, zero `eval`/`exec`/`open`)
- **Checks passed:** `461/461`
- **Clean-room `/tmp` 4-way runs:**
  - `run1`: `rc=0`, `1.30s`, `stderr=0B`, stdout SHA-256 `85efd28dcabe54316d5378ce476e86b0139a0663dc0ac8fd70e78b765db77398`
  - `run2`: `rc=0`, `1.13s`, `stderr=0B`, stdout SHA-256 `85efd28dcabe54316d5378ce476e86b0139a0663dc0ac8fd70e78b765db77398`
  - `run3`: `rc=0`, `1.20s`, `stderr=0B`, stdout SHA-256 `85efd28dcabe54316d5378ce476e86b0139a0663dc0ac8fd70e78b765db77398`
  - `run4`: `rc=0`, `1.02s`, `stderr=0B`, stdout SHA-256 `85efd28dcabe54316d5378ce476e86b0139a0663dc0ac8fd70e78b765db77398`
- **Negative mutation tests:** `neg1 rc=1` (`c3`), `neg2 rc=1` (`Q(X,0)`), `neg3 rc=1` (`rho_0`)
- **PDF build:** 3 A4 pages (`417/412/443 KB`), `pdflatex` exit `0`, zero warnings/overfulls, all 3 pages visually inspected via `pdftoppm`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25404959
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
