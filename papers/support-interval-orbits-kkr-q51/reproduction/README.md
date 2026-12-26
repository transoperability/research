# Support-interval orbits in Kim–Koberda–Rivas Question 5.1 (1.0.1)

For a hypothetical faithful interval action of the stated regularity in Question 5.1, the action on support intervals is faithful and every restricted Schreier orbit is amenable. The endpoint for a regular lattice orbit is excluded by a distortion estimate growing sublinearly in the logarithm of the path length. In Version 1.0.1, the normal-stabilizer sketch tracks the lower central series along an Engel flag to lower the common nilpotency-class bound for torsion-free nilpotent quotients (and nilpotent lattices inside virtually nilpotent quotients) from `b + b^2` to `2b - 1` (`b = ceil(1/tau) - 1 >= 1`). The existence problem remains open.

## Replay

From the extracted directory, run:

~~~sh
sha256sum -c SHA256SUMS
python3 -I -B verification/layers.py
python3 -I -B verification/verify_nilpotent_class.py
python3 -I -B -O verification/verify_nilpotent_class.py
~~~

## Reference

- Base Zenodo record (Version 1.0.0): https://doi.org/10.5281/zenodo.24942177
- Kim–Koberda–Rivas: https://arxiv.org/pdf/2010.05722v2

This archive accompanies version 1.0.1 of the paper, https://doi.org/10.5281/zenodo.25218161.
