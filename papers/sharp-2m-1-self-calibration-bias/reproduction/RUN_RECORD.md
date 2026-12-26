# RUN_RECORD — common-bias-self-calibration (1.0.0)

- Date: 2026-12-17
- Verifier: `verify_flag05_vita.py` (pure Python stdlib: fractions, itertools, random, sys)
- AST Check: `div=0 assert=0 float=0`
- Dual-mode exit codes: `-I -B` RC=0, `-I -B -O` RC=0, stdout DIFF=0
- Negative control (`--negative`, injects d1 == d2): RC=1
- `verify_flag05_vita.py` SHA-256: `1587f84fb00c03a0be8368df32a94a26b6f3ef877a9e361613086f858fae9fc2`
- stdout SHA-256: `d01cc84201f98f86ddf47d2d23f466ca11d84ebb69cebe4b2494b65e29c19750`
- `paper.pdf` SHA-256: `657747481dc94bd9d337cecc5a3190e887513e92b3995647e87f9c97d8e17a50` (public PDF version line: `Version 1.0.0 · 17 December 2026`)

## Verifier stdout
```
PASS [1/4] VITA42 exact: merges 2352 alt 6 certs 180 evals 1710
PASS [2/4] VITA44 decoder: models 45 extra_evals 180 mass 36 ranks 135
PASS [3/4] Blackout separation: d1_hi 1572082470850697/20000000000000 d2_lo 14463181/125000 d2_hi 115705449/1000000 overlap_pts 8
PASS [4/4] ALL_PASS (common-bias-self-calibration PURE STDLIB)
```

## Diff-Only Revision (1.0.0 -> 1.0.0)
- Removed `-rc1` suffix from Page 1 version line per review (`Version 1.0.0 · 17 December 2026` -> `Version 1.0.0 · 17 December 2026`). No mathematical claims, proofs, tables, figures, or verifier code changed.


## Packaging Fix (file names only)
- Renamed internal-prefixed archive filenames to `paper.pdf` and `main.tex`; updated `README.md`, `RUN_RECORD.md`, `CITATION.cff`, and rebuilt `SHA256SUMS`.
- PDF and TeX mathematical content are byte-identical to the prior approved revision.

## Packaging Fix (1.0.0)
- Ensured standalone PDF and archived `paper.pdf` are copied from the exact same single build bytes.
- `paper.pdf` SHA-256: `657747481dc94bd9d337cecc5a3190e887513e92b3995647e87f9c97d8e17a50`
- `verify_flag05_vita.py` SHA-256: `1587f84fb00c03a0be8368df32a94a26b6f3ef877a9e361613086f858fae9fc2`

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25332258
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
