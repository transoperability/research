# Reproduction record for partisan bias and mean–median difference

From the supplementary archive, run `python3 -I -B verification/verify_symmetry_polytope_20261201.py`. The verifier uses exact rational arithmetic and reads `witnesses/symmetry_polytope_witnesses_20261201.json`.

- Five equal-turnout profiles have zero mean–median difference and nonzero partisan bias. The partisan biases of those examples run from −2/9 to 1/10. The manuscript gives the district-count proof and the necessary bounds when the mean lies strictly between 1/2 and 1.
- Six profiles illustrate candidate formulas for the joint region. The grid contains 94 vote/seat pairs, 273 nonzero-bias formula comparisons and nine zero-bias midpoints. The verifier replays two explicit counterexamples to the provisional interval at zero bias. Determining the joint attainable region remains open.
- The ten-district vector in the published Appendix A construction has mean-baseline bias 1/20 and mean–median difference 1/9. The forty-district example attains 349/413 with zero mean–median difference. Its sharpness remains open.
- Two separate statewide-baseline zeros attain 477/500 and 19/20, both above the comparison value 33/35. The nine-win triple-zero profile has statewide share 3/5 and turnout ratio 27/7. In the five-district opposite-sign profile the statewide mean–median difference is −8/45 and turnout-weighted bias is 1/6.
