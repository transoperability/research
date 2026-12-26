# Source comparison and certificate scope

Tan and Zhang, [Unsupported Cyclotomic Divisors in Three-Prime Integer Tilings](https://arxiv.org/abs/2609.06677v1), give the tiles at periods 180 and 900 in Sections 8.1 and 8.2.

Kiss, Marshall, Matolcsi, and Somlai, [Nonnegative weak tilings and the Coven–Meyerowitz condition (T2)](https://arxiv.org/abs/2611.13593v1), give a failure at order 36 and period 180 in Theorem 5.1. Corollary 7.2 proves positive-definite exclusion for the dilations of their five-point tile by restricting to a subgroup.

The certificate here checks all 18 normalized set complements of the specified 30-point tile, four integer dual inequalities, and a rational weak complement of its dilation. For that rational complement the verifier tests all 20 degree-bounded prime-power candidates and computes exact remainders at orders 6 and 30. The order-six Fourier value is -6.
