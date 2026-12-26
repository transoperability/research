# Centroid branch majorization and the twenty-six-term transmission gap in trees

Henry Chan Jung, B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326
Version 1.0.0

For every tree T of order n >= 52, the sum of the 26 largest vertex transmissions minus the sum of the 26 smallest is at most its value for the path P_n, with equality only for P_n. This is the case k = 26 of Conjecture 7.2 of Tamura, Palacios and Petojevic (arXiv:2612.03860v1).

- `paper/main.tex`, `paper/main.pdf`: the paper
- `verification/verify_hta_dk26.py`: exact integer checks (Python 3 standard library)
- `expected.txt`: output of the script
- `SHA256SUMS`: checksums

Run:

    python3 -I -B verification/verify_hta_dk26.py
    shasum -a 256 -c SHA256SUMS

The run takes about 2 minutes.

License: CC BY 4.0

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25639676
