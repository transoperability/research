# Run record — version 1.0.0, December 26, 2026

| Step | Result | Evidence |
| --- | --- | --- |
| `python3 -I -B verification/verify_train_algebras.py` | PASS | Exit 0, stdout SHA-256 `ba11175b662e3e35a96cf15de2b2a56f345fdeb0abca99daa47203fcdc6300a4` (6 check lines `ok`, including negative controls rejected) |
| `python3 -I -B -O verification/verify_train_algebras.py` | PASS | Exit 0, byte-identical stdout to normal mode (AST `Assert` node count = 0) |
| `pdflatex` (3 passes) | PASS | 11 pages Letter, 335,133 bytes, 0 errors, 0 warnings, 0 overfull hboxes, max `xMax=540.01 pt` |

## Notes

- All proofs (Theorems 1–3, Corollaries 1.1–1.3, Proposition 3.1) are written out in full in `paper/main.tex`.
- Numbering of Piontkovski and Zitan's results follows arXiv:2612.40168v1 (HTML/preprint version, 24 December 2026).
- Gutiérrez Fernández (2008) was checked from the arXiv abstract (arXiv:1809.00067v1); Piontkovski and Zitan arXiv:2612.40145v1 is a preprint.
- Prior-art search (26 December 2026, covering arXiv, Zenodo, and GitHub) found no subsequent version or overlapping note; this is not a proof of priority.
- No Lean formalization is claimed.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25639553
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
