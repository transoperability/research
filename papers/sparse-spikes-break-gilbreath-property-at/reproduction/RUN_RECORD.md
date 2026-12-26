# Verification Run Record — Version 1.0.1

- Manuscript: `Sparse spikes break the Gilbreath property at linear scale` (Version 1.0.1)
- PDF: `paper/Jung_2026_gilbreath-linear-growth_1.0.1.pdf` (356887 bytes, 6 pages, SHA-256 `75ed943759227e6a2670a720866498e72bb81a24e167f229e6aca6da2de5a7bf`)
- LaTeX source: `paper/main.tex` (SHA-256 `9cdc5acfc098462c3d2894b4a520568392855eaaa2d70e3d21d3f319baf8647a`)
- Verifier: `verification/verify_gilbreath_linear_growth.py` (SHA-256 `b39662e3417763b8ad4b4dd6febe6765134f161a84651e32fe70e4a5a08bfb0f`)

## Commands and Outputs
1. `python3 -I -S -B -W error verification/verify_gilbreath_linear_growth.py --mode selfcheck`
   - Exit `0`, stderr `0` bytes:
   - `GILBREATH_LINEAR_GROWTH_PASS mode=selfcheck f2_words=2046 lb_cases=2380 mono_steps=50 nonmono_cases=128 parity_words=510`
2. `python3 -I -S -B -W error verification/verify_gilbreath_linear_growth.py --mode full`
   - Exit `0`, stderr `0` bytes:
   - `GILBREATH_LINEAR_GROWTH_PASS mode=full f2_words=8190 lb_cases=6476 mono_steps=184 nonmono_cases=8302 parity_words=2046`
3. `python3 -O -I -S -B -W error verification/verify_gilbreath_linear_growth.py --mode full`
   - Exit `0`, stderr `0` bytes, bit-identical stdout to `-I -S -B -W error`.
4. `python3 -I -S -B -W error verification/verify_gilbreath_linear_growth.py --negative`
   - Exit `1`, stderr `0` bytes:
   - `NEGATIVE_CONTROL_CAUGHT mutations=4/4`
5. `python3 -I -S -B -W error verification/verify_gilbreath_linear_growth.py --bogus`
   - Exit `2` (unknown argument rejected by `argparse`).
6. `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (3 passes): 0 warnings, 0 overfull/underfull boxes.
7. `sha256sum -c SHA256SUMS.txt`: all entries `OK`.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25648028
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
