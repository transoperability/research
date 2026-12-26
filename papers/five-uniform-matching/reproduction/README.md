# One point past the partition

Henry Chan Jung · B2AGI · TRANSOPERABILITY · December 2026

The manuscript and LaTeX source are in `paper/`. The
certificates are ordered lists of partitions. Each edge is stored as an
integer mask with vertex \(i\) at bit \(i-1\).

## Replay

Extract the archive into an empty directory. Run from its root with
Python 3.9 or later and the standard library.

```sh
shasum -a 256 -c SHA256SUMS
python3 -I -B -O verification/check_certificate.py
python3 -I -B -O verification/verify_weighted.py
python3 -I -B -O verification/verify_examples.py
```

On systems providing GNU `sha256sum`, use
`sha256sum -c SHA256SUMS` for the first command.

| Manuscript statement | Finite inputs | Successful replay |
| --- | --- | --- |
| Lemma 1, ordinary matching bounds on 21 points | Four unrestricted ranks and one forced-edge case in `certificates/unit/` | Five cases. The ranks 2–5 give 57, 514, 2,925, and 11,781. The extra case gives 11,780. |
| Lemma 1, covering and equality on the fully shifted 21-point family | The two remaining forced-edge inputs in `certificates/unit/` | Bounds 11,628 and 11,627. The checkers consume 16,439 and 16,553 partition records. |
| Lemma 4, weighted upper bounds | `certificates/weighted/` | `FOUR_COVER_21_PASS bound=11627 witnesses=25` and `EMC_STABILITY_PASS cells=237 witnesses=4856 full=4212 cover4=644 negative_control=1`. |
| Introductory table and projection fibers | Recomputed from five-sets | Four construction-count rows, each with a three-matching and no triple cover for its covering example, followed by `FIBERS_PASS boards=5 fibers=77520`. |

The numbered lemmas are linked by the slice, first-cover, projection,
and inverse-shift proofs in the manuscript. The explicit application
of Frankl and Kupavskii's Theorem 3 covers \(n\ge140\) in the covering
problem. The optional C++20 generator can regenerate the extra weighted
certificate using the following commands.

```sh
c++ -O3 -std=c++20 verification/generate_weighted.cpp -o /tmp/generate-five-uniform
/tmp/generate-five-uniform 21 6986 1 /tmp/five-uniform-021_1.cert
```

The exact replay accepts the distributed certificates independently
of the optional generator.

## Second implementation

Compile and run the separate C++20 checker from the archive root.

    c++ -O3 -std=c++20 verification/check_partitions.cpp -o /tmp/check-five-uniform
    /tmp/check-five-uniform certificates

Expected output:

    PARTITION_REPLAY_PASS unit=7 unit_records=46952 weighted=237 weighted_records=4856 four_cover_21=25

## Section 9 Upgrade Scripts (`verification/f02_upgrade/`)
Every `*.py` script directly in `verification/f02_upgrade/` runs standalone with `python3 -I -B` and exits 0 in under 1 minute (`verify339_local.py` takes ~31 s). `verification/f02_upgrade/long_running/verify715.py` defaults to a fast (~1.3 s) replay (`ast_5zero_check`, `build_tables`, and `gate1_u13_and_core_714`); pass `--full` to run the extended `cap = 715` branch-and-bound search (>5 min).

## Build Record (`paper/main.pdf`)
- Version: `1.1.9` (December 23, 2026); Previous version: `10.5281/zenodo.25554795` (v1.1.8), `10.5281/zenodo.25546790` (v1.1.7), `10.5281/zenodo.25523577` (v1.1.6), `10.5281/zenodo.25379450` (v1.1.5); earlier archived versions `10.5281/zenodo.25367531` (v1.1.3), `10.5281/zenodo.25339489` (v1.1.1), `10.5281/zenodo.25325834` (v1.1.0), and `10.5281/zenodo.25082789` (v1.0.0).
- Tool: `pdflatex` (3 passes), Creator: `LaTeX with hyperref`, Producer: `pdfTeX-1.40.24`, PDF 1.5
- CreationDate / ModDate: `2026-12-18 17:34:55 UTC`
- Size: 11 pages, A4 (`595.276 x 841.89 pts`), `278,034` bytes
- SHA-256: `0c003d6acdab865684b5261bbd69137b949a36bb30c2e1cc83ee7a5f59a06762`
- Prior deposited v1.1.5 `paper/main.pdf` note: `129,818` bytes, SHA-256 `40f93f07f837a8e0ae2f2893ed342e928d84adc72ddb29d63b5946585a646990`, `xdvipdfmx (0.1)`, `CreationDate 2026-12-18 10:57:30 UTC`.
- Keywords: `Erdos matching conjecture, covering number, extremal set theory`
- See `RUN_RECORD.md` for full version history and byte-identical non-paper verification.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25554795

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25562908
