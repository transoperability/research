# Explanations of the replay

The positive case combines the root recurrence of Turaev and John (arXiv:2611.01825v1) with the bound on the two root counts of shorter words. The generating-series argument proves the alternating convolution. The Lean statements check the recurrence, the numerical implication, small instances, and the Boolean identity in the two-negation example. The paper gives the semantic interpretation and the one-negation factorization.

The Python verifier compares direct truth tables with the exact product-sum formula over possible scope endpoints for 382 skeletons. The separately implemented cubic recurrence agrees on those instances. Its all-length correctness remains open. The two-negation example has seven parses and six functions.

The three C sources implement the positive recurrence, the positive root counts, and the best suffix complementation at equal boundaries. The script raw/build_scope_certs.py compiles them in a temporary directory and compares every recorded row to the frozen witness. The full count and increment tests reach 23 atoms, and the suffix test reaches 17 atoms. The root and increment bounds at unbounded length remain open.
