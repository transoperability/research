# Run Record — 1.0.10 (2026-12-27)

Fresh clean-room build of `weighted-body-centered-covering-1.0.10` (`paper/main.pdf`, 17 pages, A4 `595.276 x 841.89 pts`, 3-pass `pdflatex`).

- Manuscript checks: zero warnings, zero errors, zero overfull boxes; topic keywords precede house keywords; single-URL author block (`www.transoperability.com`); verbatim AI disclosure; zero `-rc` tokens or `\nolinkurl` commands.
- Dual-mode replay check: `/usr/bin/python3 -I -B -W default` and `/usr/bin/python3 -I -B -O -W default` on `verification/verify_lp_trichotomy_and_fptas.py` matched with 0-byte diff (`LP_TRICHOTOMY_AND_FPTAS_PASS sub_pts=1984 sub_pairs=12 mono=120 lip=123 sharp=9 fptas=30 neg_controls=2`).

## Release build

- Released version: 1.0.10, https://doi.org/10.5281/zenodo.25670281
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
