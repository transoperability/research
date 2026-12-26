# Run Record

- Version: `1.0.1`
- Date: `2026-12-25`
- Concept DOI: `10.5281/zenodo.25613847` (previous version v1.0.0: `10.5281/zenodo.25613848`)
- Verifier: `evidence/verify_circulant_li_li.py` (SHA-256 `72a05c8294c08140bbf4115b2103cfa215a0bc2f15a61a85afe776947b7979ea`)
- Dual-mode replay: `python3 -I -S -B -W error evidence/verify_circulant_li_li.py` and `python3 -I -S -B -O -W error evidence/verify_circulant_li_li.py` (exit `0`, stderr `0` B, `0`-byte diff, `STATUS: PASS`, `CHECKS_TOTAL: 457`, `FAILURES_COUNT: 0`, `AST_VIOLATIONS: 0`, `M_ZLL_PMP_SYMMETRY: True`, `SCANNED_ORDERED_TRIPLES_N4_14: 3003`, `SCANNED_ORDERED_TRIPLES_N15: 1092`, `UNIQUE_HIT_N15: [(15, (1, 6, 4))]`, `GLOBAL_MIN_UPPER_BOUND: m=7 (N=21, D=(1,6,8)), r_route=22/23 < 27/28`).
- Negative control: `python3 -I -S -B -W error evidence/verify_circulant_li_li.py --negative` (exit `1`, `CHECKS_TOTAL: 459`, `FAILURES_COUNT: 2`, `FIRST_FAILURE: NEG_FALSE_GAP_m=4`).
- Mutation controls: `--mutate 1..4` all exit `1` (`F3_TRANSFER_ID_m=3`, `TOTAL_PRICE_FORMULA_m=5`, `FLOW_CERT_m=4_demand load mismatch`, `GLOBAL_OPT_m=7`).
- Unknown flag rejection: `--bogus` exits `1` (`ERROR: UNKNOWN_FLAG: --bogus`).
- LaTeX build: 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (US Letter, 7 pages, 385,513 bytes, 0 warnings, 0 overfull boxes, 0 underfull boxes, 0 undefined references).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618386
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
