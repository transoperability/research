# Run Record

- `SOURCE_DATE_EPOCH=1797312000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode main.tex` (3 passes, pdfTeX backend); PDF: 6 pages, resulting PDF SHA-256: `ad44c2c0bdb3bc9ec78c7b2f35d43bc7860932982cca4be3b9c39d2729ea599f`
- `sha256sum -c SHA256SUMS`: 6/6 OK
- `python3 -I -B verification/verify_pendant_cycles_avg_eq.py`:
  `PENDANT_CYCLE_AVG_EQ_PASS exhaustive_sc=(2,2,4) canonical_m=3..14 alg_checks=407 counterchecks=3/3`
- `python3 -I -B -O verification/verify_pendant_cycles_avg_eq.py`: identical output (0-byte diff)

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25383519
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
