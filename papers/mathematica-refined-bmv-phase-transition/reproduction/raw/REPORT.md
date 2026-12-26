# Exact polynomial replay

For two positive semidefinite 3 by 3 matrices and three copies of the second letter, the evenly spaced and refined lower trace bounds follow for every index from 3 through 30. The reduction retains the geometric mean in the pairing of Daniel Hägele, arXiv:2611.00129v1. Two of the indices in this range are already covered by Hägele.

For each of the 28 quartics, the verifier builds the scaled integer polynomial, divides by the two squared edge factors, removes the stated corner orders, and checks strictly positive Bernstein coefficients on the three chart boxes. The verifier also checks the exact polynomial degrees at the two baseline indices.

For the sextic criterion on the edge x=0, all 65 indices from 3 through 67 are nonnegative. Exact dyadic Bernstein subdivision uses 73 intervals in total. At index 68, the sextic is negative and the quartic positive at y=(61/62)^3. This identifies the first failure of the sextic on the zero-eigenvalue edge among indices at least three. It establishes only the displayed quartic sign at index 68.

Run python3 -I -B verification/verify_refined_bmv_20261201.py from the directory containing SHA256SUMS. The program uses integers and fractions from the Python standard library.
