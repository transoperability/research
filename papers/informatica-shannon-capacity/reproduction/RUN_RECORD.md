# Run record — version 1.0.3, 14 December 2026

Verification and clean-room unpack of `informatica-shannon-capacity-1.0.3.zip` (Python 3.11.2, `pdflatex`).

| Step | Result | Details |
| --- | --- | --- |
| `python3 -I -B verification/verify_c23_monotonicity_and_decimals.py` | PASS | `C23_MONOTONICITY_AND_DECIMALS_PASS S3a_N=[8, 13, 3, 3, 0, 3, 3] S2a_N=[0, 1, 2, 2, 2, 2, 2] S3h_N=[8, 6, 2, 2, 0, 3, 3] K4a_N=24 C15:E=3952:16dec_bracket=PASS C19:E=15664:16dec_bracket=PASS C23:E=3040:16dec_bracket=PASS` |
| `python3 -I -B -O verification/verify_c23_monotonicity_and_decimals.py` | PASS | Byte-identical output (`DIFF=0`); AST audit: `floats=0 asserts=0 divs=0` |
| `python3 -I -B verification/verify_shannon_20261201.py` | PASS | `INFORMATICA_SHANNON_CAPACITY_PASS c15=7.3016321229901536@3952 c19=9.3572026638546072@15664 c23=11.334565884271355@3040 witness_systems=3/3 lrat_replays=2/2` |
| `pdflatex -interaction=nonstopmode main.tex` (2 passes) | PASS | 11 pages, 0 errors, 0 `Overfull \hbox` > 10pt |
| `cake_lpr` / `lean` | NOT RUN | Not installed in verification sandbox; LRAT refutations checked by Python `replay_lrat` |

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25396436
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
