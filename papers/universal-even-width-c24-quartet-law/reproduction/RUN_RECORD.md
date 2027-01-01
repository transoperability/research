# Run Record — 1.0.4

- Date: January 2, 2027
- Manuscript: `c12-even-quartet-law-1.0.4.pdf` (120419 bytes, 4 pages, A4 `595.276 x 841.89 pts`, 3-pass `pdflatex`, zero errors, zero warnings, zero overfulls, SHA-256 `f7d27b534525f97bcc9e1dca1e4f7d89d58dc572df590e71c28898c92b67c0d6`)
- LaTeX source: `c12-even-quartet-law-1.0.4.tex` (21036 bytes, SHA-256 `c6186bd28719dc00fd475948484e3b02d0a34ba8297d3ea0c2f7d9713e8e1522`)
- Verifier: `evidence/verify.py` (unchanged from `1.0.1`–`1.0.3`, 14966 bytes, SHA-256 `b86c516b531f881f9afe29bca06b6718658cc0d76776f4da9e17bdaaad14de66`, pure-stdlib, zero floats, AST self-audit PASS, read-and-print only)
- Exploratory script: `evidence/explore_table2.py` (unchanged from `1.0.3`, 6130 bytes, SHA-256 `4b8919b7a2ff4de1b32c667c96f0341966fe2b25f490c82f14e73995f1383a61`, float64 NumPy reproduction of Table 2, `||L_xy||_2` bounds, and competitor gaps; not integer certification)
- Witness file: `witnesses/c12_even_quartet_1e8_witnesses.json` (unchanged from `1.0.1`–`1.0.3`, 77143 bytes, SHA-256 `a107dd3a1bad889944a37aab986723d763a997490c5a1a9e82b7b0e840f9f951`, 12 witnesses scaled by `10^24`)

## Verification Commands and Outcomes
- `python3 -I -S -B -W error evidence/verify.py`: exit `0`, stderr `0` bytes, stdout `1928` bytes (SHA-256 `418e9ef2de6a399db95d8c3cb2a28a02b32d2bc2a63a5d0c19be9bceb25cd30c`), `OVERALL=PASS`, `SUMMARY passed=12 total=12`, `NEGATIVE_CONTROLS=PASS dmin_const=0 neg_at_6834956=7 mut_rejected=12 euler_all=True`.
- `python3 -I -S -B -W error -O evidence/verify.py`: exit `0`, stderr `0` bytes, byte-identical stdout (`418e9ef2de6a399db95d8c3cb2a28a02b32d2bc2a63a5d0c19be9bceb25cd30c`).
- `python3 -I -S -B -W error evidence/verify.py --negative`: exit `1`, `NEGATIVE_MUTATION_CHECK=FAIL_REJECTED expected=7 got_lo=6`.
- `python3 -I -S -B -W error evidence/verify.py --bogus`: exit `2`, `ERROR: unknown argument: --bogus`.
- `python3 -I -B evidence/explore_table2.py`: exit `0`, reproduced all 3 certified + 12 exploratory grids (`max diag(L_xy) = 40,812` on `(14,4)`, exact Gershgorin bound `||L_xy||_2 <= 81,624`; float64 norm max `81,501.5`).

## Prior Deposited Version Reference
- Released `1.0.3`: `https://doi.org/10.5281/zenodo.25776106` (deposited PDF `115134` bytes, SHA-256 `f89077d66c7df04e9cd3f9e8b44e21356233397c5bbb56e8a0e6e1c72753365e`; deposited `.tex` `20085` bytes, SHA-256 `fa8d227e44c17d28d058a91f1beb4c96f1aed9bc6d6dfb21eeb44d53d937e27e`). The `1.0.3` archive printed its own-version DOI (`10.5281/zenodo.25776106`) on page 1 and in `CITATION.cff`.
- This `1.0.4` archive omits an unminted own-version DOI prior to deposit.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25875789
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file c12-even-quartet-law-1.0.4.pdf was typeset again with its DOI: 120419 bytes, SHA-256 f7d27b534525f97bcc9e1dca1e4f7d89d58dc572df590e71c28898c92b67c0d6. SHA256SUMS lists the deposited bytes.
