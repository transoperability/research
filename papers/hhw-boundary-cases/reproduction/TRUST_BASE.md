# Trust base

- **Lean [L]:** Lean 4.35.0 core (no Mathlib). The model (`TestTree`, `testReply` = OR of the pool with the defective set, `Identifies`, `CostLE`) is written to match §1 of the paper and should be read against it.
- **Certificates [C]:** the C++ DAG consumer and stream checkers (compiled with any C++17 compiler) and the Python state checker; the certificate producers are not trusted. Exact SHA-256 of every input.
- **Human proofs [H]:** the first-test argument, the reduction via Leu's transfer, and the encoding of states in the certificates.
- **Literature [P]:** Hu–Hwang–Wang 1981; Leu 2008.
