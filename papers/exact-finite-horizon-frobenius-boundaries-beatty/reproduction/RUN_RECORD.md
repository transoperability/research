# Run Record — Version 1.0.2

- **Manuscript**: *Exact Finite-Horizon Frobenius Boundaries, Beatty-Defect Hole Counts, and Dual-Cap Cut-Cone Realizability*
- **Previous public version (1.0.1)**: `doi:10.5281/zenodo.25510624` (version 1.0.0: `doi:10.5281/zenodo.25446180`)
- **Revision**: `1.0.2` (post-release review patch)

## Changes Applied
1. Scoped Open Problem 2 resolution to $s = 2$ (with constructive sufficient cap for $s \ge 2$) in Abstract and Introduction.
2. Scoped full-rank certification $\det(M) \neq 0$ to the $14$ Suite 4 Fibonacci-chamber instances in Abstract, Introduction, and Theorem 4.1(a), and trimmed the unproved general unit-prefix orbit-matrix argument from the proof.
3. Corrected Theorem 4.1(b) revival timing to $V^*(Q) := \min\{V : Q(u_E) \in \mathcal{S}_V(a)\}$ with $V < V^*(Q) \le V_{\mathrm{perm}}(a)$, and scoped full rank to the two worked examples.
4. Corrected Remark 2.2 last sentence for the $(4, 11)$ hole-count peak at $V = 8$ and descent to $0$ at $V = a_2 = 11$.
5. Corrected Table 1 row $(6, 9, 10)$ label to *not pairwise coprime*.
6. Updated version/DOI metadata (`1.0.2`, placeholder `10.5281/zenodo.25547648`, labelled previous versions).

## Verification
- `verify_dualcap_frob.py`: byte-identical to version 1.0.1 (SHA-256 `54db3850f51fc0ea6aeeeaf216b2110a1b8908ce37c8280ed711b2ed8d97b808`); executed under `python3 -I -S -B` (EC=0), `-I -S -B -O` (EC=0, 0-byte diff), and `--negative` (EC=2).
- `fig_dualcap_frob.pdf`: byte-identical to version 1.0.1 (SHA-256 `74e93985410ad10e5f82440c173cdc3806240d65fe2290649f93b0abad7a7f3a`).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25547648
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
