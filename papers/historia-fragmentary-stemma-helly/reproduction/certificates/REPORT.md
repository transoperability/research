# Reproduction record for fragmentary stemma obstructions

Lean 4.35.0 checks the rooted cascade and its common-reference unrooted lift for every k ≥ 3. The four declarations state joint incompatibility and construct extensions after each deletion. The mapping records their signatures and hypotheses. Their tree interpretation uses the laminar and compatible-split display criteria.

The Python replay exhausts the reported rooted and unrooted census sizes, regenerates the three CNF inputs byte for byte and verifies their DRAT refutations. The displayed S5 example has respectively 1, 1, 1, 1 and 9 completing maximal trees after deletion. The exact unit-weight collation gives optima 12, 11, 10 and 9. The three negative controls exercise extension and refutation checks.

Use CPython 3.9.6 and put a compatible drat-trim executable on PATH. The executable used for the replay had SHA-256 `bb37b55681acf15ca85057dbbb84224abe1230b453288ff83780de9055f6948d`. Kissat is needed only to generate new proofs. The archive contains the three proofs used by the replay.
