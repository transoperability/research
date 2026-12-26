# Exact certificates for APPT purity comparisons

The verifier checks all 1,694 stated dimension pairs and all seven stored spectra against Tran's exact three-eigenvalue family and both inner-polytope purity candidates. It verifies the spectrum table, strict scalar inequalities for the seven stored spectra, and the negative weighted inequality at the unweighted 4 by 16 obstruction.

For each dimension 4 by n with 16 through 27, it enumerates active vertex systems on positive supports in the ordered spectral difference coordinates. Those supports have at most one index in the interval where the inequality prefix columns coincide. The system uses the three head–tail inequalities, with the weighted inequality also used at n=16. After feasibility checks and exact rational comparisons, the unique maximizing spectrum is central in all twelve cases. The unweighted 4 by 16 polytope has one above-central vertex. Tran's Theorem A supplies the regime n at least 28.

The asymptotic lower bound on the eventual threshold follows analytically from the purity gap and rounding-error formula in the manuscript. No proposed asymptotic improvement to Tran's upper bound is part of the certificate.

Run:

```sh
python3 -I -B -O verification/verify_appt_purity_20261201.py
```
