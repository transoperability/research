# Run record — version 1.0.3, 19 December 2026

Clean-room verification of `techne-origami-cosheaf-control-1.0.3.zip`:

| Step | Result | Scope / Notes | Last line |
| --- | --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 14/14 files verified | `14/14 OK` |
| `python3 -I -B verification/verify_origami_cosheaf_v1.py` (and `-O`) | PASS | Pure stdlib (`argparse`, `fractions`, `time`); `DIFF=0`, 0 `assert` | `ORIGAMI_COSHEAF_PASS miura_10x10_opt=36/100 flat_10x10_opt=100/100 slit4x4_opt=13/16 diamond_circuits=4/4 rosette_OPT=3 rosette_GREEDY=4 chain3_OPT=9 chain3_GREEDY=12 flat_rosette_OPT=11` |
| `python3 -I -B verification/verify_origami_cosheaf_v2.py` (and `-O`) | PASS | Pure stdlib (`argparse`, `fractions`, `json`, `pathlib`, `time`); `DIFF=0`, 0 `assert` | `ORIGAMI_COSHEAF_PASS miura_10x10_opt=36/100 flat_10x10_opt=100/100 slit4x4_opt=13/16 diamond_circuits=4/4 rosette_OPT=3 rosette_GREEDY=4 chain3_OPT=9 chain3_GREEDY=12 flat_rosette_OPT=11` |
| `python3 -I -B verification/verify_origami_cosheaf_v3.py` (and `-O`) | PASS | Pure stdlib (`argparse`, `fractions`, `json`, `pathlib`, `time`); `DIFF=0`, 0 `assert` | `ORIGAMI_COSHEAF_PASS miura_10x10_opt=36/100 flat_10x10_opt=100/100 slit4x4_opt=13/16 diamond_circuits=4/4 rosette_OPT=3 rosette_GREEDY=4 chain3_OPT=9 chain3_GREEDY=12 flat_rosette_OPT=11` |
| `python3 -I -B verification/verify_weighted_matroid_counterexample.py` (and `-O`) | PASS | Pure-integer check (`DIFF=0`, 0 `assert`, 0 imports) | `WEIGHTED_COUNTEREXAMPLE_PASS greedy_cost=6(f1,f2) ratio_greedy_cost=6(f1,f2) opt_cost=5(f3)` |
| `paper/main.pdf` | UNCHANGED | Carried forward verbatim from 1.0.4 (18 pages, 299689 bytes, SHA-256 `6dfc5e3fc61d223b5f5bab8933d6c417fbfe591aff1dee5fa270b008404861b4`) | `unchanged` |

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25421718
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
