# Replay and scope

The single-track Gray code from complemented cycling register orbits has maximum period 262,044 at length 18 and 1,073,740,740 at length 30. The unrestricted maximum at both lengths remains open.

Run `python3 -I -B verification/verify_stgc_20261201.py` from the supplement directory. The replay uses only the Python standard library.

- Length 18. The verifier expands the 7,279-word list and checks all 262,044 rows for distinctness, cyclic adjacency, and the specified relative track shifts. It also checks the omitted orbit by reconstructing a representative from its loop, verifies that the orbit has 36 elements, and checks that it is disjoint from the array.
- Length 30. The verifier checks the entire set of five matchings at the short-period vertices, both concrete alignments at each of the two distinguished transitions, the residue test, and the count of 17,895,679 full orbits. The paper supplies the existence proof for the code using Fink's theorem and the alignment changes. The 17,895,679-word generating list has not been materialized.
- Length 6. The verifier checks the period-24 code given by Zhang et al., Sensors 18 (2018), 2728, Table A4. Its even period quotient illustrates the scope of the register parity constraint. https://doi.org/10.3390/s18082728

The orbit count uses the exact-period decomposition for self-dual sequences described by Etzion, arXiv:2512.09655v3, Section II. The circuit construction extends the prime-half-length proof of Shi and Dai, arXiv:2611.36149v1.
