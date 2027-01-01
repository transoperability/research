# Sharp Degree Thresholds for Symmetric Three-Column Quasi-Uniform Arrays (v1.0.1)

**Author:** Henry Chan Jung — B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · https://www.transoperability.com
**License:** CC-BY-4.0
**Date:** 2027-01-01
**Status:** Revision candidate v1.0.1 following post-release review.

## Release Summary & Checksums

- `main.pdf`: 114801 bytes, 7 pages, A4 (`595.276 x 841.89 pts`), SHA-256 `e1495228e94563b660fd0c8257abeb7be4354f1d308572954bce95d8801fbd89`
- `main.tex`: SHA-256 `1766cfe28100df12d9c81fedbc95cec1995ff802bfdad272d6128f34283f63d8`
- `verify_quasi_uniform_bounds.py`: SHA-256 `61ec9d3add2f4dd0d3141e2c6247c704d7db3758bf2c780dded58fa26f8a9531`
- `verify_quasi_uniform_bounds.c`: SHA-256 `a1bab18690751f161dad4211c06706ea38911a1e6fdc42185d5b7306dc853e7a`
- `CITATION.cff`: SHA-256 `8ee93ac9b99a7b8759358db9df20ee9240e695271e8dc7a56c3d4d4faa3f2893`

## Changes in v1.0.1

- Corrected citation numbering to Q. Chen and M. Cheng, *Quasi-Uniform Arrays With Three Columns* (arXiv:2612.50986v1): `Theorem 3.7` to `Theorem III.8`, `Lemma 6.2` to `Lemma XI.2`, and `Section VII-D (Open Problem 3)` to `Section XV-D (Open Problem 3)`.
- Corrected the naming of `srg(27, 16, 10, 8)` as the Schlafli graph itself (its complement is `srg(27, 10, 1, 5)`).
- Added DOI `10.1017/9781009057226` to the Brouwer and Van Maldeghem (2022) reference and added a brief Acknowledgments paragraph before `Use of AI tools.`.
- Verification scripts (`verify_quasi_uniform_bounds.py` and `verify_quasi_uniform_bounds.c`) are unchanged and bit-identical to v1.0.0.

## Reproduction

```bash
python3 -I -S -B verify_quasi_uniform_bounds.py
python3 -I -B -O verify_quasi_uniform_bounds.py
gcc -std=c99 -Wall -Wextra -Werror -O2 verify_quasi_uniform_bounds.c -o verify_quasi_uniform_bounds
./verify_quasi_uniform_bounds
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25867547
