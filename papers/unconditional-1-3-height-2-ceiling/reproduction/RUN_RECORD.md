# Run Record

- Version: `1.0.3`
- Date: `2026-12-24`
- Previous public version: `1.0.2` (`10.5281/zenodo.25547492`)
- Previous version: `1.0.1` (`10.5281/zenodo.25513291`)
- Concept record: `10.5281/zenodo.25472791`
- Verifier: `python3 -I -S -B -W error verify_univonethird.py` and `python3 -I -S -B -O -W error verify_univonethird.py` (exit `0`, `0`-byte diff, `VERIFICATION COMPLETE: defects=0`); `--negative` exits `2`.
- Verifier SHA-256: `332410a0149e3a912a50de907538479ac86ceea4ae823c96a517f6ac55f116fb` (unchanged from 1.0.2).
- Independent even-core check (`h = s+1, q = s-1`, `s = 2..5`): Apéry closure, `d_m = 3s`, `t - e = 3s^2 - 4s = floor((d^2-4d+1)/3)` (`4, 15, 32, 55`), and gap `2s - 1` (`3, 5, 7, 9`) confirmed.
- LaTeX build: 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (A4, 0 overfull boxes, 0 undefined references).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25615304
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
