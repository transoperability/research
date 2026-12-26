# Reproduction record for the circular three-planet tidal model

The model follows the order-zero dissipative linearization in Couturier, Leleu and Delisle, Section 3.9, arXiv:2611.39183v1. The manuscript derives the characteristic quintic on the two spin–orbit constraints. Positive residues give three negative real roots and one growing conjugate pair. The real part of the pair is strictly below the spin-response expression, which in turn is at most the stated ceiling.

Run `python3 -I -B verification/verify_3p0r_tides_20261201.py` from the archived root. For twelve cases the script checks the numerical roots and computes a scaled floating-point determinant from a separately assembled matrix. Its maximum diagnostic is 6.22e-49 and nine evaluations would have met the former small-pivot cutoff. The determinant diagnostic does not provide interval enclosures for the roots. The nine common-multiplier cases give a maximum relative error of 8.00e-07 against the computed growth rate.

The five Table 4 harmonics have two interior cosine roots, certified by Sturm variations, and two additional stationary angles at zero and pi. The numerical main-well width and frequency increases are 27.51% and 14.62%. The unequal-eccentricity witness checks a local drift sign. Global escape and capture fractions require orbit ensembles.
