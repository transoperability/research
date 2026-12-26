# Centroid branch majorization and the twenty-one-term transmission gap in trees

Henry Chan Jung, B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Version 1.0.0

For every tree T of order n >= 42, the sum of the 21 largest vertex transmissions minus the sum of the 21 smallest is at most its value for the path P_n, with equality only for P_n. This is the case k = 21 of Conjecture 7.2 of Tamura, Palacios and Petojevic (arXiv:2612.03860v1).

- `paper/main.tex`, `paper/main.pdf`: the paper
- `verification/verify_hta_dk21.py`: exact integer checks (Python 3 standard library)
- `expected.txt`: output of the script
- `SHA256SUMS`: checksums

Run:

    python3 -I -B verification/verify_hta_dk21.py
    shasum -a 256 -c SHA256SUMS

The run takes about 10 seconds.

License: CC BY 4.0

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639579
