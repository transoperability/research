# Morse-perfect Laplacian eigenmodes on stiff 12-layer twisted torus bundles

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
Website: https://www.transoperability.com  
Version: 1.0.10 (January 1, 2027; Concept DOI: `10.5281/zenodo.25614116`; previous public version `1.0.9`: `10.5281/zenodo.25846361`; prior `1.0.8`: `10.5281/zenodo.25832604`)  
License: CC-BY-4.0

## Contents
- `c12-asymptotic-survival-1.0.10.pdf` — Candidate manuscript (`pdfLaTeX`, 3 passes, A4, 6 pages, 105005 bytes, SHA-256 `3f8db1ae60d3e43a640d52491853698c710bf79f243e6da730dcd51ff6ba0e98`).
- `c12-asymptotic-survival-1.0.10.tex` — LaTeX source (25768 bytes, SHA-256 `ddc23e6575a4c028c05fe3ba65524df344bae234923f96fc778e1d510d8b5108`).
- `evidence/verify.py` — Pure-stdlib exact-integer verifier (17385 bytes, SHA-256 `5c3241f0ea84b4c313c2b113aa2159ee0b2e6604ac7edc41f000be792b56c606`).
- `witnesses/c12_asymptotic_wz1e8_witnesses.json` — All 27 certified integer witnesses (164662 bytes, SHA-256 `d81521d497def8be922b95ecd38122208b5607ca7aad5a039ffbc11e2267d5fb`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error evidence/verify.py
python3 -I -S -B -O -W error evidence/verify.py
```
Both runs exit 0 with identical stdout (3097 bytes, SHA-256 `d392e9bb5f648aeeeb2ceda271408f225bc51c29ccd3c8e2716da93653759e3e`, ending with `OVERALL=PASS`) and empty stderr. `--negative` exits 1; `--bogus` exits 2.

## Rayleigh quotient table

Exact Rayleigh quotient `mu = v^T L v / ||v||^2` for each of the 27 certified witnesses (`witnesses/c12_asymptotic_wz1e8_witnesses.json`); every `mu` lies inside its certified bracket `[lo, hi]`, and `gamma0 = floor(min(mu - lo, hi - mu))`.

| Grid | Seam | j | [lo, hi] | gamma0 | mu |
| --- | --- | --- | --- | --- | --- |
| (6,4) | untwisted | 1 | [10095, 10109] | 6 | 10102.09 |
| (6,4) | untwisted | 2 | [10104, 10118] | 6 | 10111.03 |
| (6,4) | untwisted | 3 | [20256, 20296] | 19 | 20276.98 |
| (6,4) | untwisted | 4 | [20278, 20318] | 19 | 20298.33 |
| (6,4) | half_twist | 12 | [6824905, 6824919] | 6 | 6824912.07 |
| (6,4) | half_twist | 13 | [6824914, 6824928] | 6 | 6824921.02 |
| (6,4) | half_twist | 14 | [6824955, 6824969] | 6 | 6824962.30 |
| (6,4) | half_twist | 15 | [6824964, 6824978] | 6 | 6824971.24 |
| (6,4) | point_inv | 14 | [6834937, 6835197] | 129 | 6835067.88 |
| (6,4) | point_inv | 15 | [6835069, 6835329] | 129 | 6835199.24 |
| (7,3) | untwisted | 1 | [7602, 7612] | 4 | 7607.52 |
| (7,3) | untwisted | 2 | [7609, 7619] | 4 | 7614.39 |
| (7,3) | untwisted | 5 | [30385, 30451] | 32 | 30418.54 |
| (7,3) | untwisted | 6 | [30420, 30486] | 32 | 30453.21 |
| (7,3) | half_twist | 3 | [583942, 583956] | 6 | 583949.01 |
| (7,3) | half_twist | 4 | [583950, 583964] | 6 | 583957.49 |
| (7,3) | point_inv | 11 | [6822389, 6822461] | 35 | 6822425.46 |
| (7,3) | point_inv | 12 | [6822427, 6822499] | 35 | 6822463.28 |
| (7,4) | untwisted | 1 | [7606, 7616] | 4 | 7611.67 |
| (7,4) | untwisted | 2 | [7613, 7623] | 4 | 7618.56 |
| (7,4) | untwisted | 3 | [20271, 20309] | 18 | 20290.68 |
| (7,4) | untwisted | 4 | [20291, 20329] | 18 | 20310.73 |
| (7,4) | half_twist | 4 | [583953, 583969] | 7 | 583961.96 |
| (7,4) | half_twist | 5 | [583963, 583979] | 7 | 583971.51 |
| (7,4) | point_inv | 2 | [15851, 24729] | 4438 | 20291.00 |
| (7,4) | point_inv | 16 | [6834950, 6835210] | 129 | 6835080.38 |
| (7,4) | point_inv | 17 | [6835081, 6835341] | 129 | 6835211.74 |

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25857654
