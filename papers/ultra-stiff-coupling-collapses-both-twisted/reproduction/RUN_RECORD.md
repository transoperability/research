# Run Record

Date: January 1, 2027 (UTC)
Version: `1.0.4`

## Build & Artifact Hashes

- Engine: `pdfTeX` (3-pass compile, exit `0`, 0 warnings, 0 errors, 0 overfull/underfull boxes, 0 undefined references)
- `c12-ultra-stiff-collapse-1.0.4.pdf`: `120,593` bytes, `3` pages, A4 (`595.276 x 841.89 pts`), `Title: Ultra-Stiff Coupling Collapses Both Twisted Seam Families in C12 Large-Grid 3D Morse Perfection`, `Author: Henry Chan Jung`
  SHA-256: `cbdd44fa8c163bffc9bfd4a306eae11719ce2ba955194eb93e5534a24b7b8217`
- `c12-ultra-stiff-collapse-1.0.4.tex`: `18,629` bytes
  SHA-256: `f18802203b5803f9dd58c63eaa99b361f563f71dd735ab4786d4ab4809d2497f`
- `evidence/verify.py`: `16,884` bytes (unchanged from v1.0.3)
  SHA-256: `a36858791e9942848ba5a0e452b4cbe56186106bd82406a13f99504b63230afb`
- `evidence/exploratory_sweep.py`: `2,630` bytes (unchanged from v1.0.3)
  SHA-256: `244d7929ee91751dae13151a5b3eb58162f920f080e33e26a448447caff463f6`
- `witnesses/c12_ultra_stiff_1e6_witnesses.json`: `182,678` bytes (20 witnesses, integer scale `10^30`, unchanged from v1.0.2/v1.0.3)
  SHA-256: `bdb1149c4073ad98e4485e818522361a425b1a99b3dd7e5c6485c0a0fd3867ed`

## Prior Released Version Reference (v1.0.3)

- Released v1.0.3 DOI: `10.5281/zenodo.25772360`
- Released `c12-ultra-stiff-collapse-1.0.3.pdf`: `119,899` bytes, SHA-256 `c5e52a6536d660443f51a3cc69b65f9275b2e3ddb5dcdfd63e161ca79fc7ec0d`
- Released `c12-ultra-stiff-collapse-1.0.3.tex`: `18,145` bytes, SHA-256 `8e5779b11d1c2d0a5aa843cb48a95058d27522489d583517c0b070bed4bf4b25`

## Verification Results

1. Davis--Kahan constant-4 exact check across all 20 witnesses (verified inside the full replay below, `4 * res2 < gamma0^2 * dmin^2 * norm2^2`):
   - `DK4_CHECK ok=20/20 max_ratio=2.298e-29 worst=(7, 4, 'untwisted', 3)`
2. CLI & AST controls on `evidence/verify.py`:
   - `--negative` (fail-fast): exit `1`, `AST_SELF_AUDIT=PASS viols=[]`, `WITNESS_SHA16=bdb1149c4073ad98`, `NEGATIVE_CONTROL_REJECTED: wrong norm2^3 exponent fails 10x scale invariance.`
   - `--bogus`: exit `2` (`usage: verify.py [--negative]`)
3. Full `evidence/verify.py` dual-mode replay: `python3 -I -B evidence/verify.py` and `python3 -I -B -O evidence/verify.py` both exit `0` with empty `stderr` and byte-identical `stdout` (2,308 bytes, SHA-256 `70aa89f7f94a3bfa1c223b7be2a4da92126a309046998ea63647a5faa69d58e6`, ending `OVERALL=PASS`); all 20/20 witnesses pass inertia brackets, constant-4 Davis--Kahan bounds, and `(1,3,3,1)` Morse counts for both `v` and `-v`.
4. Metadata checks (actual PDF):
   - Four-line signature on page 1: `Henry Chan Jung` / `B2AGI · TRANSOPERABILITY` / `ORCID 0009-0007-6512-3326` (linked) / `www.transoperability.com` (linked, no trailing slash, no `.org`).
   - House keywords retained in `pdfkeywords`, visible `Keywords:` line, `README.md`, and `CITATION.cff` (topic keywords first).
   - No unminted own-version DOI on page 1, in `README.md`, or in `CITATION.cff`.
   - Exact AI-use paragraph appears once, immediately before References.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25869837
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file c12-ultra-stiff-collapse-1.0.4.pdf was typeset again with its DOI: 120593 bytes, SHA-256 cbdd44fa8c163bffc9bfd4a306eae11719ce2ba955194eb93e5534a24b7b8217. SHA256SUMS lists the deposited bytes.
