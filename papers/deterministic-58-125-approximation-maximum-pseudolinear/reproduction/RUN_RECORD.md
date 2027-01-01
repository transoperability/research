# Run Record — Version 1.0.1

- Date: 2027-01-01
- Python: 3.11.2
- Compiler: `pdflatex` (2 passes, 0 warnings, 0 overfull/underfull boxes)
- Paper: `main.pdf` — 6 pages, A4 (`595.276 x 841.89 pts`)
- `main.pdf` SHA-256: `8fd0ec1b3585e4486a61dc482c24e478d962a5214eb5b470a6595252783773fc`
- `main.tex` SHA-256: `cfd04df8f53e036e13c483883272170b66794d6f401217634204ba32fa50da56`
- `verify_convex_crossing_approx.py` SHA-256: `c5af02d9afb21b791140a6ca65c3eb1ebd238c8d6aacc4cf7c827f229532a9c2`
- Verifier runtime: ~25 s under `python3 -I -S -B verify_convex_crossing_approx.py` (exit `0`, `ALL_CHECKS_PASSED`)
- Verifier stdout SHA-256: `17ad9d4655b514732d2e55e6c30c89b34f4d5f6a446813a0aa1c0c2e6a1779b9`
- Negative controls: `--negative 1..4` all exit `1`; `--bogus` and `--negative 5` exit `2`
- Note: `-O` produces identical stdout (reproducibility check only; strips assertions). `L_0(rho) = (1757/2000)*rho` relies on `alpha_GW > 0.878567` (Goemans & Williamson, 1995).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25864628
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file main.pdf was typeset again with its DOI: 181418 bytes, SHA-256 db2c0f45c0727b8c44b818123d5f8f3c2b043e5a9d17d9bc1289c330a110eeae. SHA256SUMS lists the deposited bytes.
