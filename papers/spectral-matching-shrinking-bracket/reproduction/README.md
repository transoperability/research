# Sign certificates for a bracket of width 1/(24β) around the crossing parameter of Ma, Shan and Chen

Henry Chan Jung · B2AGI · TRANSOPERABILITY · Version 1.0.1

Ma, Shan and Chen determine a spectral threshold by the crossing of two polynomial roots. We bound the crossing parameter in an interval of width 1/(24β). Rounding the endpoints gives the same threshold for a set of matching numbers of natural density one. A Pell orbit gives infinitely many exceptions to endpoint agreement, and rational bisection resolves one such case.

Run from the extracted directory, using Python 3.10 or later with the standard library.

    sha256sum -c SHA256SUMS
    python3 -I -B verification/sign_certificate/verify_spectral_matching_density1.py
    python3 -I -B verification/sign_certificate/verify_pell_orbit_counterexample.py

Repeat with -O. Expected output is in witnesses/. The proof of the crossing comparison and the density argument are in paper/main.pdf. The finite checks do not replace them.

Sources: https://arxiv.org/abs/2612.01284v1 and https://doi.org/10.5281/zenodo.24984985

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25228016
