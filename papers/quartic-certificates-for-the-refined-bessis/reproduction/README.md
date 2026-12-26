# Quartic certificates for the refined Bessis–Moussa–Villani inequality

Twenty additional exact quartic certificate cells for three-dimensional matrices, full-interval `[0, 1]` edge certificates along `x = 0` for 98 values of `n`, and a conditional obstruction to a specified triangle-local proof method in higher dimension.

## Replay

From the extracted directory, check `sha256sum -c SHA256SUMS` and run the following commands:

- `python3 -I -B verification/independent_recheck_cells/recheck_cells.py inputs/verify_refined_bmv_20261201.py`
- `python3 -I -B verification/quartic_edge/verify_edge_interval.py`
- `cd verification/triangle_split && python3 -I -B verify_triangle_half_weight.py`
- `cd verification/triangle_split && python3 -I -B verify_triangle_bound.py`

## Reference

- Baseline preprint: https://doi.org/10.5281/zenodo.24989301
- Reference background: https://arxiv.org/abs/2611.00129v1
- Project pages: https://www.transoperability.com/ | https://www.transoperability.org/

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25533331
