# Reproduction

Check the archive with `shasum -a 256 -c SHA256SUMS`. Then run `python3 -I -B verification/verify.py` from the unpacked archive root.

## Replay results

The recorded run used Python 3.12.13 and the standard library. The optimized run produced the same output. The verifier puts AF targets first, so tri_free counts only the remaining triangle-free classes.

At six vertices the 120 classes without a four-clique split into 17 AF classes, 28 additional triangle-free classes, 72 classes with a spectral certificate, and three classes refuted by the three-vertex path. The maximum cutoff among the 72 classes is 35. The separate tree certificates cover two classes containing a four-clique with 300 labelled graphs in total. Both groups of three negative controls must pass.

This archive accompanies version 1.0.2 of the paper, https://doi.org/10.5281/zenodo.25210111.
