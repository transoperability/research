# Above half density, the Hamilton cycle bonus stays bounded

Henry Chan Jung, December 2026.

The paper gives an upper bound on the number of Hamilton cycles relative to the random benchmark at the same density, obtains the sharp limsup at Turán densities, and determines the half-set question at density one half.

## Reproduce the finite calculations

From the extracted archive root, run:

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verification/verify.py

The Python program uses the standard library. Compare its output with verification/expected-output.txt. It verifies the mass identity on 90 seeded symmetric inputs, counts cycles in five balanced tripartite graphs, checks five regular graphs of exact density 1−1/k, and verifies three odd-order contraction counts. The smallest tripartite and exact-density counts are also checked by direct permutation enumeration. The asymptotic results follow from the proofs in the paper and from Divoux–Wang's Proposition 5.1, cited there.

## Build the manuscript

The archive includes the typeset PDF and its LaTeX source in paper/. Run Tectonic from that directory:

    cd paper
    tectonic main.tex

The included figure is ready to use. To redraw it, run python3 verification/plot_regimes.py from the archive root with Matplotlib and NumPy available. Use the checksum command before rebuilding or redrawing.
