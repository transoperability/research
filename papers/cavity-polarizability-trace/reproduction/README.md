# A One-Electron Trace Rule for Cavity Polarizability

Henry Chan Jung · B2AGI · TRANSOPERABILITY · 1.0.0
https://www.transoperability.com/ · https://www.transoperability.org/
Keywords include B2AGI, Transoperability, Theory of Transoperability, ToT.

Build main.tex with Tectonic. Run from this directory with Python 3.

    shasum -a 256 -c SHA256SUMS
    python3 -I -B hydrogen.py
    python3 -I -B -O hydrogen.py

Compare each run to expected.txt. The rational calculation uses the supplied hydrogen wavefunction polynomials and a fixed static field along z. It tests the parallel and transverse integrals. It does not justify the spectral interchange for the Stark continuum.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25141020
