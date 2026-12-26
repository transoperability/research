# Exact Batched Hermite Obstructions, Small-Field Collapse, and Zero-Divisor Ring Thresholds for Polynomial Quotient Checks (v1.0.3)

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY
ORCID: https://orcid.org/0009-0007-6512-3326
Website: https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: 10.5281/zenodo.25289027
Previous public version (1.0.2): https://doi.org/10.5281/zenodo.25615288
Version 1.0.1: https://doi.org/10.5281/zenodo.25547295
Version 1.0.0: https://doi.org/10.5281/zenodo.25289028

Pure-integer verification suite and LaTeX manuscript analyzing batched Hasse-Hermite polynomial quotient checks, small-field collapse at $L \ge q + 1$, and zero-divisor ring thresholds over $\mathbb{Z}/n\mathbb{Z}$.

From the unpacked root (Python 3.9 or later):

    sha256sum -c SHA256SUMS
    python3 -I -S -B -W error verify.py
    python3 -I -S -B -W error -O verify.py
    python3 -I -S -B -W error verify.py --negative

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25622277
