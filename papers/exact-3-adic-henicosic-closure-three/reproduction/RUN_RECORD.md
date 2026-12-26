# Run Record — Version 1.0.1

Date: 2026-12-24 (UTC)

## Fast Exact Series Verification (`--skip-b`)
- Command: `python3 -I -B verification/verify_mod92709463147897837085761925410587_henicosic.py --skip-b`
- Optimized check: `python3 -I -B -O verification/verify_mod92709463147897837085761925410587_henicosic.py --skip-b`
- Result: `SKIP_B passed=57 failed=0` (exit code `0`)
- Dual-mode byte diff (`normal` vs `-O`): `0 bytes`
- stdout SHA-256: `6b0e22eea1847d2acd9bf4a62694324e34f61d94712a4a7c07e5f229e3462e8d`

## Negative Controls & Argument Validation
- `--skip-b --mutate 1`: exit `1` (`SKIP_B passed=44 failed=13`)
- `--skip-b --mutate 2`: exit `1` (`SKIP_B passed=54 failed=3`)
- `--skip-b --mutate 3`: exit `1` (`SKIP_B passed=54 failed=3`)
- `--bogus`: exit `2` (`ERROR: unknown or invalid argument: --bogus`)

## Runtime Bottleneck Note
- The full `B = 3^14 = 4782969` shifted-factorial loop was **not** re-timed to completion in this environment (expected to exceed 350 s in constrained VMs); core series, Theorem 1 prerequisite, and `k = 45` cancellation checks are verified above with `--skip-b`.

## Typesetting & Checksums
- `python3 -I -B paper/generate_fig.py`: regenerated `paper/fig1_henicosic_3p67.pdf` (22 KB).
- 2-pass `pdflatex -interaction=nonstopmode main.tex`: 5 pages, 412,658 bytes, 0 errors, 0 overfull `\hbox`, 0 undefined references.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25622270
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
