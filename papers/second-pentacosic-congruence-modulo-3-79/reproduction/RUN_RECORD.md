# Run Record

- Version: 1.0.1 (revision of 1.0.0, https://doi.org/10.5281/zenodo.25542070)
- Concept DOI: https://doi.org/10.5281/zenodo.25542069
- Target modulus: `3^79 = 49269609804781974438694403402127765867`
- Reduced modulus: `3^76 = 1824800363140073127359051977856583921`
- Certified range: `0 <= k < 120` (no claim for `k >= 120`)
- Window: pentacosic (`m = 25`), second level (`c_25 mod 3^76`, `v_3 = 74`, `u_9 = 5`; `v_3(c_{26,27,28}) = 77, 78, 81`)
- Shift-lifting engine: `B = 3^16` ceiling hit (`2*3^79 mod 3^80`), promoted to `B = 3^17 = 129140163` (`defect = 0 mod 3^80`)
- Twin repunit tower: `62 <= m <= 67` certified; `m = 66` coincides at `2*3^78 mod 3^79`, `m = 67` vanishes mod `3^79`
- Verifier: `verification/verify_mod49269609804781974438694403402127765867_pentacosic.py`
- Result: `passed=99 failed=0 VERIFY_STATUS=PASS` (dual-mode `-I -B` vs `-I -B -O`, zero-byte diff, empty stderr)
- Stdout SHA-256: `3e7b223b6c8b4c3650ad718f1140b659d047af965a1c81c84221724bbda7850b`
- Negative controls: `--mutate 1/2/3` each exit `1` (`passed=98 failed=1 VERIFY_STATUS=FAIL`); unrecognized flag `--bogus` exits `2`
- Typesetting: 2-pass `pdflatex`, 5 pages, 0 errors, 0 overfull `\hbox`
- Date: 2026-12-24

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25612342
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
