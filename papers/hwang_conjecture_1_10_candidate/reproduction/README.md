# Hwang Conjecture 1.10 — candidate proof and verification supplement

Henry Chan Jung · December 2026

This archive contains the TeX source for the candidate and the finite
algebraic checks and selected Lean lemmas that accompany it. The
complete convergence argument remains a proof candidate.

From a clean extraction, run the following with Python 3 and Lean 4.35.0:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verify_algebraic_gates.py
    python3 -I -B -O check_rank.py
    python3 -I -B -O verify_incidence_and_stabilizer.py
    lean -DwarningAsError=true HwangConvergence.lean

The exact checks recover stabilizer dimensions 7 and 12 and exercise
finite incidence tomography and rank calculations. The independent
implementations check 544 rational incidence matrices on 83 profiles
and 680 operators on 34 positive-degree profiles. The Lean file
establishes 12 supporting statements about degree recovery, bracket
length bounds under the stated hypotheses, and rank arithmetic.
The Jacobi inclusion, transport of formal determinantal ideals, and
analytic convergence are mathematical arguments in the candidate proof.
