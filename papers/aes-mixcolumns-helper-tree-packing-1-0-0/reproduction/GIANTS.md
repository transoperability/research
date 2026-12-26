# Literature and scope

- NIST, FIPS 197-upd1, Section 5.1.3 gives the MixColumns transformation. [Standard](https://doi.org/10.6028/NIST.FIPS.197-upd1)
- Wang, Zhao, Liu, and Sun, Theorem 3 gives at least 60 gates for 4-by-4 MDS arrays with eight-bit blocks and 31 for four-bit blocks. Each matrix here passes all 69 required block rank checks. [Theorem 3](https://arxiv.org/html/2612.03031v1#S5.Thmtheorem3)
- Jérémy Jean gives an 88-gate forward MixColumns construction in Algorithm 1. NIST's circuit list links an 88-gate, depth-five forward realization. Its 86-gate, depth-at-most-five number is a challenge target. [Jean's preprint](https://eprint.iacr.org/2026/1481) · [NIST circuit list](https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits)
- Pandey, Section 4 and Figure 3, distinguishes the bit-level counting floor from the word-level bound of Venkateswarlu et al. and discusses certificate coverage. [Pandey, Section 4](https://arxiv.org/html/2609.20873v1#S4) · [Venkateswarlu–Kesarwani–Sarkar](https://doi.org/10.46586/tosc.v2022.i4.266-290)
- Boyar and Find give cancellation-free lower bounds for Sierpiński matrices and for families built from Andreev's extremal graphs. [Boyar–Find, Proposition 3 and Corollary 1](https://arxiv.org/html/1207.5321)
