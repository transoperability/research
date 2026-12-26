# Translation quotient for the 128-word bound

`classes.json` lists all 213 kernels up to coordinate permutation, with the 80 core entries marked by `distinct_nonzero: true`. Run `python3 -B enum_classes.py /tmp/quotient-classes.json` to regenerate the list. Each class is represented by the multiplicities of the eight possible generator columns, modulo the 168 invertible binary $3\times3$ matrices. The checks count kernel words and verify quotient-map rank and the minimum-distance condition.

## Class 21

The ten directions in the quotient are (1,2,4,8,16,32,48,64,80,96), encoded by seven binary bits. Write a word as (x+16y), with $x\in\mathbb F_2^4$ and $y\in\mathbb F_2^3$. There are 16 layers indexed by $x$, with eight points per layer. Only the first four directions travel between layers; each goes to one adjacent layer, at the same $y$.

Let $e$ be the number of empty layers and $m$ the number of centres. Each empty layer needs at least eight centres in its four adjacent layers. Counting across the empty layers, the first centre of every occupied adjacent layer contributes at most (4e) in total. Every remaining centre is counted at most four times. Hence $8e\le4e+4(m-(16-e))$, so $m\ge16$. A matching cover places one centre per layer, with $y=0$ or $7$ according to the low bit of $x$. Within the layer one point is missed, and the neighbour across the low bit covers exactly that point. The bundled `Class21.lean` gives the layer-count and coordinate checks. From the `lean` directory after dependency setup, run `lake env lean ../evidence/quotient/Class21.lean`.

The other core classes use archived DRAT verification. This class list and the class-21 proof do not replay those refutations. The detached records and proofs, or deterministic regeneration where proof files are unavailable, are required for that part of the result.

For an independent Burnside count, run `python3 -B audit_classes.py`. With
`--archive PATH` it also binds the historical class maps and per-class job
logs to the 79 DRAT verdicts. This verifies the coverage and logged input
identifiers, not a regeneration or replay of each historical CNF and proof.
