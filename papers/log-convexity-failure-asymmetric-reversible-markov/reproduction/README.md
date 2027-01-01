# Log-Convexity Failure in Asymmetric Reversible Markov Temporal Information (v1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
URL: www.transoperability.com
Date: January 1, 2027
Pages: 6 pages (A4, 595.276 x 841.89 pts)

## Files and Checksums
- `markov_temporal_info_1.0.0.pdf`: SHA-256 `325595a9f47ae6d51eeb6c87fcf6d4161b8a71f9c6a9b074176ccd3576d9ad70` (104316 bytes, 6 pages)
- `paper/main.tex`: SHA-256 `fdd724aebbb2b17d18137aeea54cda47569781337c94981aaa8a5805a522d0cf`
- `verify_temporal_info.py`: SHA-256 `51c4b2f85d22e0b9b9789633f0290c70a91cecfbf4ecf9d64258e6b361509600`

## Running the Verifier
From this archive root, run with no arguments:
```
python3 -I -B verify_temporal_info.py
python3 -I -B -O verify_temporal_info.py
```
Both modes produce byte-identical output and exit with status 0. Negative self-tests run with `--negative 1`, `--negative 2`, or `--negative 3` (each exits with status 1).

## Reference
Wojciech Szpankowski and Ugo Vaccaro, *Temporal Information*, arXiv:2612.48381v1 (2026).

## Disclosures
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25856807
