# Four-bin Legendre laws with prescribed uniform moments

The exact rational replay checks finite Legendre moments across degrees `d=2..20`, multi-bin sign cancellation, width scaling, four rational scaling instances, and six negative controls. The estimation bounds have hand proofs in the manuscript (`paper/main.pdf`).

## Replay

Use Python 3.9 or newer from the extracted folder.

    sha256sum -c SHA256SUMS
    python3 -I -B verification/verify_legendre.py
    python3 -I -B -O verification/verify_legendre.py

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25174309
