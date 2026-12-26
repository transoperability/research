# Cyclic Rotation Limits a Length-21 Binary Code at Distance Ten to 32 Words

- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Homepages:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT
- **Baseline Record (v1.0.0):** https://doi.org/10.5281/zenodo.25070730

## Reproduction

1. Verify archive integrity from the unpacked root:
   `sha256sum -c SHA256SUMS` (or `shasum -a 256 -c SHA256SUMS`)
2. Run the exact Python verifier:
   `python3 -I -B verification/verify.py`
   (and `python3 -I -B -O verification/verify.py`)
   Expected output:
   `CYCLIC_21_10_PASS max_size=32 total_orbits=99880 admissible=2816 compatible_pairs=5315 witness=32 min_distance=10`
3. Optional independent C11 enumeration:
   `cc -O2 -std=c11 inputs/census.c -o census && ./census`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25173487
