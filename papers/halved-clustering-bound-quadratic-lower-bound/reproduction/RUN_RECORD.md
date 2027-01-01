# Run Record — v1.0.3

- Date: January 1, 2027
- Title: Asymptotically halved clustering bound and quadratic block-omission lower bound for chordal-partition Hadwiger colouring
- Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- Status: Revision candidate v1.0.3 (concept DOI `10.5281/zenodo.25827979`; prior public versions: v1.0.0 at `10.5281/zenodo.25827980`, v1.0.1 at `10.5281/zenodo.25838962`, v1.0.2 at `10.5281/zenodo.25849871`; no own-version DOI minted for 1.0.3)
- Compiler: `pdfLaTeX` (3 passes), Pages: 7, Page size: 595.276 x 841.89 pts (A4), 0 errors, 0 warnings, 0 overfull boxes, 0 underfull boxes.
- `paper/main.pdf`: 123144 bytes, SHA-256 `a7a9f1185a35bfec1487ab19e2ae6f99d66c5198f0664ba5fc9deec3f43f56e4`
- `paper/main.tex`: 30522 bytes, SHA-256 `c48f0356047ab2af53be4d5817a401e6399653d42021ee8dd510c81adf6fa859`
- `verify_fractional_hadwiger_clustering.py`: 20337 bytes, SHA-256 `79e84e47e9c51ae257e82422181bb2a6be51798d6a1cac58429b2ef1c2eee7ff` (unchanged from v1.0.2)
- Verifier dual mode (`-I -S -B -W error` vs `-O`): exit 0 / 0, stderr 0 bytes, diff 0 bytes, stdout 239 bytes (`e5e1ade5c009bd0dbf702e9d049d7aa84ef34cd8c8c7f1be6f3ec0d11c07a3d0`)
- Negative controls (`--negative 1..4`): exit [1, 1, 1, 1]; `--bogus`: exit 2.

## Key revisions from v1.0.2

- Defined `c_frac^*(r)` and `c_block^*(r)` in `N ∪ {∞}` as infimum/supremum and clarified Corollary 1's quantifier over all nonempty finite simple graphs `G`.
- Added the derivation `(r-1) + (3r-6) + (2r-3)(r-1) = 2r^2 - r - 4` for the working baseline in Section 1.
- Added cut-vertex consequences (endpoint separation and `S_j` laminarity) and the explicit `t = 2` single-bridge argument in Theorem 1.
- Added Cames van Batenburg (2026) bibliography entry, sentinel-summation sentence in Theorem 2, rows `r = 7` and `r = 9` in Table 2, `T_3(3) = S_3(3) = 3` proof, `T_4(4)` witness omission list, and Appendix T4 block statistics (72 blocks, `|Z| <= 4`, `t ∈ {0, 2}`).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25856460
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 123144 bytes, SHA-256 a7a9f1185a35bfec1487ab19e2ae6f99d66c5198f0664ba5fc9deec3f43f56e4. SHA256SUMS lists the deposited bytes.
