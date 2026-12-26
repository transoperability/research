# Run record — version 1.0.4, 25 December 2026

Fresh run on `mathematica-gj-even-sum-1.0.4`.

| Step | Result | Time | Output / Last line |
| --- | --- | --- | --- |
| `python3 -I -B verification/verify_local_to_global_v1.py` | PASS | 0.064 s | `roots_verified=9, total_leaves=41, direct_unconditional_lifts=39, singleton_split_AB_lifts=2, colour_exhaustion_certified=false` (stdout SHA-256 `2427578ae07a42ffd26f924bf374f5f43c952e369afadad8b7136d398dee82c4`) |
| `python3 -I -B -O verification/verify_local_to_global_v1.py` | PASS | — | Byte-identical stdout with `-I -B` |
| `python3 -B verification/check_review_scope_20261130.py` (and `-O`) | PASS | — | `All three witness-persistence controls passed` |
| Invalid CLI args (`--bogus`, `-x`, `--help`, `foo bar`) | PASS | — | Exit status `2` with usage message on stderr |
| Negative controls (drop row 7; change alt `r` from 4 to 5) | PASS | — | Row 7 drop re-collides primary pair; `r=5` separates Subcase B pair |
| `pdflatex main.tex` (3 passes) | PASS | — | 0 warnings, 0 overfull/underfull boxes, 4 pages |

## Prior releases

- Version 1.0.3 (13 December 2026): https://doi.org/10.5281/zenodo.25535122 (superseded by 1.0.4 scope alignment and CLI/metadata fixes).
- Version 1.0.2 (9 December 2026): https://doi.org/10.5281/zenodo.24984683.
- Version 1.0.0 (1 December 2026): initial release (`shasum -a 256 -c SHA256SUMS` 21/21 OK; `check_review_scope_20261130.py` PASS 0.1 s; `tectonic main.tex` 0 warnings, 3 pages).

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25628118
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
