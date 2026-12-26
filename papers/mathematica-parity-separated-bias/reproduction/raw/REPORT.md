# Exact even parity comparisons through 4000

The integer table checks verify the even range 8 through 4000 of Conjecture 10.1, the upper comparison from Remark 10.2 on even n from 2 through 4000 with equality exactly at 2 and 6, and the sufficient inequality of Remark 10.4 for Conjecture 10.3(i) on the same range. These references are to [Alanazi, Kalita, Mahanta, and Saikia, arXiv:2611.38934v1](https://arxiv.org/abs/2611.38934v1).

The accompanying paper gives the recurrence, initialization, and exact distinction between Conventions A and BW. The main checker compares direct enumeration through 18 and the six bias pairs in Remark 10.2 against the tables. The equality checker tests all even entries through 4000, including strictness at n=4.

The coefficient check compares each P_r and G_r for r=1,...,5 through degree 35 and verifies the displayed Cauchy transformation for r=1,2,3 through degree 35.

The additional cutoff calculation evaluates the specified rational expressions at m=2000. Their upper endpoints are at most 0.5697 and 0.4410. The derivation of bounds for the relevant partition coefficients on the full integration circle and the extension to all larger m are separate analytic obligations.

From the root of the extracted archive, run:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B -O verification/verify_parity_bias_20261202.py
    python3 -I -B -O verification/verify_parity_bias_eq26_20261202.py
