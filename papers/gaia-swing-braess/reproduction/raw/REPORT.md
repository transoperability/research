# Reproduction record for the swing equation and the five-node examples

The archived program checks the mechanical-step barrier residual and the linear formulas for the peak frequency and inertia cutoff. The numerical single-line example has sampled peak load 2.000000 against the linear value 1.575889. At inertia 50 the displayed damping laws give sampled load peaks 0.2695 and 0.3864. The analytical phase peaks at inertias 2.5 and 5.5 bracket the relay threshold.

Run `python3 -I -B verification/verify_gaia_braess_20261201.py` from the supplementary archive. The synthetic five-node runs use fourth-order Runge–Kutta with relay checks at the step boundaries. At both specified step sizes the run gives totals 2, 8, and 3. At the finer step the checker also compares the identities and step indices of the first reported relay events. Continuous-time crossing and cascade counts require validated event bounds.
