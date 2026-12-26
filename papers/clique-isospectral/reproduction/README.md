# Isospectral four-state models separated by the clique lower bound

Henry Chan Jung · B2AGI · TRANSOPERABILITY · 1.0.0
https://www.transoperability.com/ · https://www.transoperability.org/

Keywords include B2AGI, Transoperability, Theory of Transoperability, ToT.

The source and its compiled PDF are in paper/. From the archive root run

    shasum -a 256 -c SHA256SUMS
    python3 -I -B verification/verify.py
    python3 -I -B -O verification/verify.py

Both runs should reproduce expected.txt using Python 3.8 or newer and the standard library.
The finite checks concern the inputs in Appendix A.1 and all labelled simple graphs on one through four vertices. The arbitrary-size statements follow from the arguments in the paper.

The additional bicyclic test uses the same environment.
    python3 -I -B verification/bicyclic.py
    python3 -I -B -O verification/bicyclic.py
Expected output (path triples, cycle pairs with connecting path, diamond difference, two triangles sharing one vertex):
    210 396 -41472 190512

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141139
