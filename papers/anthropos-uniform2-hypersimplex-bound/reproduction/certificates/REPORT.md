# Verification scope for the uniform-pair guarantees

For a plurality cap r* below 1/2, the paper's conditional theorem transfers any base distortion D < 3 to a capped mixture of uniform distinct pairs. For r*=2/5 and a base contribution 1/6, its two coefficients are 17137/6000 and 17753/6000. The coefficient calculation depends on the cited base guarantees. The hand proof covers real voter weights and the greedy pair decomposition.

The three-candidate family gives a lower bound (k+2)/2 for all capped lotteries and an exact minimum (k+3)/2 in the displayed metric. There is no uniform finite distortion bound in this class when profiles with plurality share arbitrarily close to 1 are included. The general high-plurality bound 5/2 remains a proposed objective. The positive control checks arithmetic comparisons involving 5/2.

The Lean file checks the scaled averaging, mixture, cap, barrier and local subtraction inequalities. The Python checker recomputes exact costs for the finite tables and checks the archived witness for the star mixtures and barrier instances. The paper supplies the metric consistency arguments, the pair-decomposition termination argument, and the transfer from unweighted to weighted elections.

Source comparison: [Cai et al., §8](https://arxiv.org/html/2602.08871v2), [Seddighin and Seddighin, Theorem 3.1, Example 1 and §10](https://arxiv.org/html/2611.39974v1), [Cai et al., Theorem 6](https://arxiv.org/html/2609.08259v2).
