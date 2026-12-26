# Clique-Minimizing Binary Models on Four Colors

Henry Chan Jung · December 2026

This supplement contains the manuscript source and reproducible finite
certificates for the four-color classification.

Run from a clean extraction using Python 3:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify_classification.py orbits_replay.csv
    cmp orbits.csv orbits_replay.csv
    python3 -I -B -O verify_structural_checks.py

The orbit table uses the lexicographically least upper-triangular bit
string, including the diagonal, under simultaneous row and column
permutations. The bit order is row-major. Each row gives the size of
the orbit, the number of positive eigenvalues, the classification, and
its certificate. A finite witness is recorded for each negative orbit.

The first program computes exact orbital membership and finite
counterexamples using principal-minor coefficients and integer power
comparisons. It also checks the 98 finite cases in the proof for the
path model with one loop. The second program uses separate polynomial
and graph-count calculations and checks the five-vertex consequences
of the three-spin reduction.

The paper contains the analytic arguments that complement these
finite certificates. Both programs use the Python standard library.

Optional Lean companion

RewardLift.lean uses Lean 4.35.0 and Mathlib 4.35.0. Run it from
a matching Mathlib project with:

    lake env lean /path/to/RewardLift.lean

Its five lemmas verify the eigenvectors and spanning formula for the
three-spin matrix at mean weight one half, the quadratic-form identity
and the nonpositivity bound on a codimension-one plane for reciprocal
mean weight at most two, and the power-mean inequality used in the
graph comparison. The graph argument and the application of Lee–Seo
Theorem 1.2 are given in the manuscript.

To verify every recorded negative witness from the orbit table with direct
core color enumeration and exact powers:

    python3 -I -B -O verify_witness_table.py

The table gives 56 negative orbits, representing 705 labelled matrices.
A corona's leaves can be summed independently before counting core colorings.
