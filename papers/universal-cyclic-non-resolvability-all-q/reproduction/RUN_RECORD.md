# Run Record

## Deterministic Verification
- Command 1: `python3 -I -B verification/verify.py` (exit 0)
- Command 2: `python3 -I -B -O verification/verify.py` (exit 0)
- Diff between modes: 0 bytes
- Result: `ORDER25_ACFU_PASS ast=(0, 0, 0, 0, 0, 0) cyc=23 gf9=9 z25_blk=1500 z25_res=0 z25_orbits=3 z25_m30=30 z25_part=8640000 z5sq_blk=600 z5sq_nonsub=0 z5sq_sub6=6 z5sq_orbits=1 z5sq_same=120 z5sq_diff=12000 z5sq_part=1454400`
- Script SHA-256: `54ba55311de5494ca4198d30b49071b6b324a4d1dea7564ba5076cedbca59379`
- Stdout SHA-256: `f5cbd031c20803e30dbc50bf6a3f0931fc42d11289165500b6fe348f28640d12`

## Negative Controls and Fail-Closed Argument Check
- `python3 -I -B verification/verify.py --negative-bad-block`: exit 1 (`NEGATIVE_TRIGGERED corrupted_block_rejected`)
- `python3 -I -B verification/verify.py --negative-bad-count`: exit 1 (`NEGATIVE_TRIGGERED Expected 1501 total Z/25Z blocks, got 1500`)
- `python3 -I -B verification/verify.py --negative-bad-witness`: exit 1 (`NEGATIVE_TRIGGERED witness_mismatch_detected`)
- `python3 -I -B verification/verify.py --bogus`: exit 2 (`ERROR: unrecognized arguments: ['--bogus']`)

## Deterministic LaTeX Build
- Command: 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1`
- `paper/main.tex`: `16,262` bytes, SHA-256 `c1ae000321166fce5d0aa6bde0d225354b67e873b7a5f2dfddb63e4e54b754a6`
- `paper/main.pdf`: 4 pages, A4 (`595.276 x 841.89 pts`), `90,919` bytes, SHA-256 `71198e3f642d271103ce7219b24490f1d37ddc648c0e291263a412b2cd7033a9` (0 errors, 0 warnings, 0 overfull hboxes, 0 underfull hboxes)
- Revision scope: post-release review update to Open Question 1, Section 2 heading, and exact `Use of AI tools.` placement before References.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25873063
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 90919 bytes, SHA-256 71198e3f642d271103ce7219b24490f1d37ddc648c0e291263a412b2cd7033a9. SHA256SUMS lists the deposited bytes.
