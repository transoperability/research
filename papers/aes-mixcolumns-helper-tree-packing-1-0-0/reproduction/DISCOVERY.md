# Helper forests and XOR gate counts

Let M be an invertible binary matrix. Assume that every sum of one through five distinct rows has Hamming weight at least three and every sum of six distinct rows has weight at least two. In a minimum circuit, each output gate is represented by an edge or a mark in a forest on the auxiliary gates, including isolated vertices. Distinct input marks are at distance at least four, and an output mark is at distance at least four from every input mark. Each vertex has at most one mark and each component has at most one output mark.

A component of size c accounts for at most B(c) = c + floor(max(c - 3, 0) / 2) outputs. For a forest of total size s, superadditivity bounds the sum of these capacities by B(s). A minimum circuit with n outputs therefore has n + s gates with B(s) at least n. The paper gives the complete hand proof of the circuit reduction.

The algebraic checker recomputes the rank, minimum row weights and all 69 block submatrices of each MixColumns panel. It also computes the partition recurrence and tests three negative controls. The Lean certificate checks the component inequalities, the superadditivity and aggregation step, and the endpoints 55 and 28 for component lists sufficient for 32 and 16 outputs. The circuit reduction and matrix computations are outside Lean.

The lower bounds 60 and 31 from Wang et al., Theorem 3, apply to the two block-MDS panels. Jean gives an 88-gate circuit for the 32-bit panel. The marked-helper argument supplies a separate proof method. See the paper for replay commands and literature.
