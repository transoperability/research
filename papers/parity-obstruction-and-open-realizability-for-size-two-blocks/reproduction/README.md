# Parity Obstruction and Universal Open Realizability for Size-Two Negative Blocks on the Lorentz Cut-Cone Boundary

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.2 (`doi:10.5281/zenodo.25547469`)  
**Previous version:** `doi:10.5281/zenodo.25512411`  
**License:** CC-BY-4.0  
**Web:** https://www.transoperability.com/ · https://www.transoperability.org/

## Contents

- `parity22_1.0.2.pdf` — Compiled manuscript (8 pages, 478367 bytes, SHA-256 `39591a0d7c8876ea605f51631d88c70692dfc9482f4bd606c598669f4e5b188a`).
- `parity-obstruction-and-open-realizability-for-size-two-blocks.tex` — Complete LaTeX source.
- `verify_parity_size_two_blocks.py` — Pure standard-library exact-rational and `Q(sqrt(2))` verifier (zero floats, zero `assert`, byte-identical to Versions 1.0.0 and 1.0.1, SHA-256 `f36026a84ff963d68fb5e3a553a510322c6ee35c2c9451f3af542f7858e83aa2`).
- `CITATION.cff` — Citation File Format 1.2.0 metadata.
- `LICENSE` — CC-BY-4.0 license text.
- `RUN_RECORD.txt` — Exact build and verification record.
- `SHA256SUMS.txt` — Cryptographic manifest for all archive members (excluding itself).

## Changes from Version 1.0.1

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25512411`):

- Scoped the opening sentences of the Abstract and Section 1 precisely to block-symmetric realizability for `m = 3` and `m = p_1 + 1` and necessary conditions for arbitrary positive scalings at `p_1 = 3`.
- Repaired the collapse proof in Remark 2 using `W_1 = 0 => q_(1,j) = 0` and the scaling sandwich `d_j = 2 h_1 / a_1` (yielding `(eta_2, eta_3) = (1, 1)`), and added the self-contained proof covering arbitrary positive `d_j`.
- Proved in Section 1 that global balance `1^T u = 0` is automatic for every positive diagonal scaling `D` with `D C D = M`, defined `Lor_n^+` explicitly, clarified the motivation paragraph and Section 4 negative-block count (`m - 1 = p_1 >= 3`), and noted finite-instance computational verification in the Abstract and Section 5.

## Verification

```bash
python3 -I -S -B verify_parity_size_two_blocks.py
python3 -I -S -B -O verify_parity_size_two_blocks.py
python3 -I -S -B verify_parity_size_two_blocks.py --negative
sha256sum -c SHA256SUMS.txt
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25547469
