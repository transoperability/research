# Run Record — Version 1.0.2

- **Manuscript**: *Apéry-Pivot Universal Syzygy-Box Completeness, O(1) Direct Witness Construction, and Sharp Floor Dominance for Arbitrary Numerical Semigroups*
- **Previous public version (1.0.1)**: `doi:10.5281/zenodo.25511062` (concept record `doi:10.5281/zenodo.25454218`)
- **Revision**: `1.0.2` (post-release review patch; placeholder DOI `doi:10.5281/zenodo.25546673`)

## Changes Applied
1. **Remark 3.2 (multi-pivot freedom)**: Corrected the statement that larger pivots yield smaller $V_p$ to state that $V_p$ may decrease or increase, with explicit examples $a=(3,5)$ ($3 \to 2$) and $a=(6,7,8,9)$ ($4 \to 5$).
2. **Section 4.1 (compact Lorentz lifts)**: Scoped full midpoint rank $s$ under $+1/+2$ cap increases to several tested tuples (not automatic; $(5,4)$ and $(6,5)$ for $a=(3,5)$ have midpoint rank $1$), and clarified affine dimension $s-1$ versus homogenized linear span dimension $s$.
3. **Abstract (generator pinning)**: Scoped $V_j = 1$ pinning to generators unused by the chosen Apéry witnesses (noting witnesses can always be chosen over a minimal generating subset).
4. **Introduction, second paragraph (pairwise-circuit margin)**: Removed the false "only when" necessity claim for pairwise coprimality, keeping the sufficient pairwise-coprime formula and comparable-size order remark.
5. **Metadata**: Updated version to `1.0.2` across `main.tex`, `CITATION.cff`, and `README.md`, with `Previous public version (1.0.1): doi:10.5281/zenodo.25511062`.

## Build & Verification
- **Verifier**: `verify_aperypivot_frob.py` is unchanged byte-for-byte from version `1.0.1` (SHA-256 `af4999466f0073ff488abcf925da14de65aebdfbbc230b14d5190d8b0449bc10`). Dual-mode execution (`python3 -I -B` and `python3 -I -B -O`) verified with zero byte difference.
- **Figure**: `fig_aperypivot_frob.pdf` is unchanged byte-for-byte from version `1.0.1` (SHA-256 `66021ff40a5045ff2eb9b00428e67291b668592a011af5dac3bca910097716a2`).
- **LaTeX compile**: 3-pass `pdflatex` producing `aperypivot_frob_1.0.2.pdf` (7 pages, A4, 374,187 bytes, zero errors, zero warnings, zero Overfull/Underfull boxes). Adjusted page margin slightly (`1in` → `0.97in`) so reference `[10]` stays cleanly on page 7.

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25546673
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
