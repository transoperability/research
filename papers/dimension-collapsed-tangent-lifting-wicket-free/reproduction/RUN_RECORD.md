# Run Record

## Version
- Version: 1.0.0 (January 1, 2027)
- Building on: B. Móricz and Z. L. Nagy, *Linear hypergraphs without triangles and wickets via finite geometry*, `arXiv:2612.50041v1` (2026)

## Deterministic Verification
- Python 3 verifier: `verification/verify_wicket_lift.py` (SHA-256 `4e064814f00b683cddd7deb4efda8da047bce1a82d6bbdd77af0fdc86cc485e8`)
  - `python3 -I -B verification/verify_wicket_lift.py` → exit `0`
  - `python3 -I -B -O verification/verify_wicket_lift.py` → exit `0`
  - Dual-mode diff: `0` bytes (stdout SHA-256 `b617bc482c3b1b5f12a09807918a38a664a42e447c482f2d123a82fb8de4efc6`)
  - Negative controls `--negative 1` through `--negative 4` → all exit `1`
- ISO C99 verifier: `verification/verify_wicket_lift.c` (SHA-256 `98930489c23b1cddcd1d815ef83f1e938f0d2c8444349b759b70bd69a9f6da2f`)
  - `gcc -std=c99 -O2 -Wall -Wextra -o /tmp/verify_wicket_lift verification/verify_wicket_lift.c` → exit `0`, 0 warnings
  - Cross-language diff (Python vs C99 stdout): `0` bytes
- Lean 4.35.0 certificate: `proof_files/verify_wicket_lift.lean` (SHA-256 `3cdf96816e520fb2130f1cdd92e04837e09e81cb6a8afe30c117b3b7b37372c0`, 24 theorems; Lean binary not installed in this VM)
- Exact stdout:
  - `CHECK1_TRANSLATION_FREE_WITNESSES PASS w=3/3 no5_tested=714`
  - `CHECK2_CONIC_EXTERIOR_SLOPES PASS types=9 f7_f11_5subsets=OK`
  - `CHECK3_CYCLE_SUBGRAPHS_AND_GAINS PASS cycles=3 prob_r=5..50 gain_q7>115M`
  - `CHECK4_EDEL_BIERBRAUER_CAP PASS pg6_3=99 ag6_3=89 pairs=4851`
  - `CHECK5_REMARK_AVOIDING_AND_CHAR2 PASS f7=2 f13=3 f19=4 f16=6`
  - `ALL_5_CHECKS_PASS MORICZ_NAGY_2612_50041_WICKET_LIFT`

## Deterministic LaTeX Build
- Command: 3-pass `pdflatex` with `SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1`
- Source: `paper/main.tex` (SHA-256 `3315377bd082f5f95e0143e671c9d94433b6c5a3c8abe72d6a7e55c28812f7e0`)
- Output: `paper/main.pdf` (5 pages, A4 `595.276 x 841.89 pts`, 464,999 bytes, 0 warnings, 0 overfull/underfull hboxes, SHA-256 `66f0a6f603390807a5c59d51e06c54d1d6484bd0fe4504ff4b343f2e1e7bd136`)

## Update (Theorem 3 proof & AI-use placement)
- Added explicit definition and proof for Theorem 3 (`ex_L^(r)(n,{T,W})` and `epsilon_r^new`) following post-release review.
- Placed exact `Use of AI tools.` paragraph before References.
- Rebuilt `paper/main.pdf`: 116361 bytes, SHA-256 `660587cec8fe503ab543dd4093c2ca1166a4ccf2e5c223d79e1e9d442845b255`.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25870018
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 116361 bytes, SHA-256 660587cec8fe503ab543dd4093c2ca1166a4ccf2e5c223d79e1e9d442845b255. SHA256SUMS lists the deposited bytes.
