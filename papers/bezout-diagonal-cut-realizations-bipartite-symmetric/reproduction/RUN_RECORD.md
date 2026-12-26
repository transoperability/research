# Run Record — Version 1.0.5

- **Manuscript:** *Bezout Diagonal Cut Realizations of Bipartite-Symmetric Lorentzian Matrices*
- **Author:** Henry Chan Jung (`ORCID 0009-0007-6512-3326`)
- **Version:** `1.0.5` (`December 2026`)
- **Previous Version:** `doi:10.5281/zenodo.25574242` (v1.0.4; concept DOI `doi:10.5281/zenodo.25404542`)

## 1. Exact Rational Verifier Audit

- **Script:** `verify_bipartite_dcut.py` (unchanged from v1.0.4; `14,857` bytes, SHA-256 `6bb250e2f24a988b3039b69bc6fef8a91454f611e63f3b56a429359679c19899`)
- **Compliance:** stdlib only (`fractions`, `hashlib`, `itertools`, `json`, `math`, `sys`); AST check: `0` float literals, `0` `float()` calls, `0` `assert` statements.
- **Normal run:** `python3 -I -S -B -W error verify_bipartite_dcut.py` -> exit `0`, empty `stderr`
- **Optimized run:** `python3 -O -I -S -B -W error verify_bipartite_dcut.py` -> exit `0`, empty `stderr`
- **Byte-identical stdout SHA-256:** `8d3651786069f83bccca8149aba0303315a8c342f2df132b30c030469851310a`
- **Payload digest:** `VERIFICATION_SHA256=49c427854e490cceea788313f03e76e0cc6b69545fa4d64c6b37a3f1ab0c61db` (`cut_obstruction_pairs_checked: 55`, `bezout_coprime_pairs_3_to_200: 11933`, `block_realization_modes_2_to_20: {bezout-2cut: 99, p=2-family: 9, uniform-gcd: 82}`, `explicit_cut_by_cut_nxn_pairs: 7`, `"status": "PASS"`)
- **Negative control:** `python3 -I -S -B -W error verify_bipartite_dcut.py --negative` -> exit `2` (`NEGATIVE_CONTROL_RESULT: pair=(3,4) bad_cut_sum=1 mu_bad=5/2>T=2 w1_bad=-12`; `NEGATIVE_CONTROL_EXPECTED_FAIL: rigidity and moment-range violations rejected (exit 2)`)

## 2. Manuscript Build Record

- **Compiler:** `pdfTeX-1.40.24`, 3 consecutive passes (`pdflatex -interaction=nonstopmode -halt-on-error bipartite-lorentzian-dcut.tex`)
- **Log hygiene:** `0` errors, `0` warnings, `0` overfull/underfull boxes
- **Output PDF:** `bipartite_lorentzian_dcut_1.0.5.pdf`
  - Pages: `11` (A4, `595.276 x 841.89 pts`)
  - Size: `450,964` bytes
  - SHA-256: `c044090b415ac723c18b1c29c488c677c2e13d11f0bb420e83091ba72c2413af`
- **LaTeX Source:** `bipartite-lorentzian-dcut.tex`
  - Size: `42,553` bytes
  - SHA-256: `6eff9e6b290400ca5a2f50a8a637ff7bcd0e15be91516a1f9324c111c34800b7`

## 3. Manifest Check

```bash
sha256sum -c SHA256SUMS.txt
```

All 8 tracked files pass `sha256sum -c SHA256SUMS.txt` after fresh archive extraction.

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25649283
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
