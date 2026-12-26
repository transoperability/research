# Run record — version 1.0.0, December 2026

Fresh clean-room unpack of `multimode-reversible-chains-1.0.0.zip` into an empty folder.
Requires Python >= 3.9 (standard library only; verified on `Python 3.11.2`).

| Step | Result | Last line / Status |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS.txt` | PASS | 8/8 OK; file set equals manifest |
| `verification/verify_multimode_reversible_chains.py` (`-I -S -B -W error` vs `-O -I -S -B -W error`) | PASS | `MULTIMODE_VERIFIER_PASS thm1=(poly_m2_to_6=exact,cmr_pos=190/190) thm2=(cont_zero=6/6,hahn_chains=10/10) thm3=(haar_d3=8/8,helmert_d4=5/3,dmax_indep=3,tree_d4_ordered=ok)` (0-byte diff, empty stderr) |
| `verification/verify_multimode_reversible_chains.py --negative` (`-I -S -B -W error`) | PASS (exit `2`) | `NEGATIVE_REJECTED: d=4 Helmert over-ceiling rho=5003/3000 yields negative conductance min_J=-3/50000` |
| `verification/MultimodeReversibleChains.lean` (`lean -DwarningAsError=true`, Lean 4.35 during preparation) | PASS (recorded; Lean 4 not installed in packaging sandbox) | 0 `sorryAx`, 0 custom axioms, 0 warnings |
| `pdflatex` 3-pass (`paper/main.tex`) | PASS | 0 warnings, 0 overfulls, 10 pages |

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25552195
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
