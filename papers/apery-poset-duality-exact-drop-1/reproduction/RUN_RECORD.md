# Run Record — Version 1.0.2

- **Manuscript**: *Apéry Poset Duality, Exact Drop-1 Rigidity (e = t + 1), and the Collapse of the Irreducible 3-Plateau for General Numerical Semigroups on Positive Syzygy Boxes*
- **Revision**: `1.0.2` (post-release review patch)
- **Previous public version (1.0.1)**: `10.5281/zenodo.25511138`
- **Version 1.0.0**: `10.5281/zenodo.25457758`
- **Concept DOI**: `10.5281/zenodo.25457757`
- **This revision DOI**: `10.5281/zenodo.25546716` (placeholder)

## Changes Applied
1. **Table 1, row 4 (Section 3, regime split for $e - t \ge 3$)**: Split the previous row `Irreducible (t in {1,2}, e - t >= 3): 13` into `Irreducible (symmetric or pseudo-symmetric, e - t >= 3): 10` (min drop `3`, theory bound `3`) and `Reducible (t = 2, e - t >= 3): 3` (min drop `3`, theory bound `>= 2` by Corollary 2.2, witness `<7,8,9,10,11>`). The three excluded semigroups `<7,8,9,11,12>` (`PF = {10,13}`), `<7,8,9,10,12>` (`PF = {11,13}`), and `<7,8,9,10,11>` (`PF = {12,13}`) have odd $g_F = 13$ and type $t = 2$, so they are reducible rather than pseudo-symmetric. Updated the Table 1 caption to note that the last three rows are overlapping sub-regimes with $e - t \ge 3$, and replaced `$t \in \{1, 2\}$` with `irreducible semigroups` (or `symmetric and pseudo-symmetric`) in equation (3), Section 3, and the Figure 1 caption. Replaced `(reducible, t >= 3)` with `(reducible)` in the abstract and introduction.
2. **Abstract wording (fourth sentence)**: Replaced `Here we resolve the general (reducible, t >= 3) regime and uncover two contrasting phenomena.` with `Here we turn to the general (reducible) regime and prove two contrasting results.`
3. **Minor clarifications**: Changed `starting at (e, t) = (7, 4)` to `already at (e, t) = (7, 4)` in the introduction, and stated $e(S(a)) \ge 2$ explicitly in Corollary 2.2.
4. **Metadata and author block**: Updated version to `1.0.2`, added `www.transoperability.org` to the PDF author block, set DOI placeholder `doi:10.5281/zenodo.25546716`, and explicitly labelled previous public version (`1.0.1`), version `1.0.0`, and concept DOI.

## Build & Verification
- **LaTeX compile**: 3-pass `pdflatex` produced `gendroprigid_1.0.2.pdf` (9 pages, US Letter, 420,452 bytes, SHA-256 `7278accd3158886bd72a397cde404e10e7a36eac196a0d74afa3a75727aa0a20`, zero errors, zero warnings, zero overfull/underfull boxes).
- **Verifier**: `verify_gendroprigid.py` is unchanged byte-for-byte from version `1.0.1` (SHA-256 `fde122b571884d50ed3ab6ef5c56906339371317a450f553ee65e108ff2c7274`). Dual-mode isolated runs (`python3 -I -S -B verify_gendroprigid.py` and `-I -S -B -O`) both exited with code `0` and produced byte-identical stdout (0-byte diff). Negative control (`--negative`) exited with code `2`.
- **Counterexample check**: Independent exact enumeration confirmed `<7,8,9,11,12>` (`PF={10,13}`), `<7,8,9,10,12>` (`PF={11,13}`), and `<7,8,9,10,11>` (`PF={12,13}`) each have $g_F=13$, $e=5$, $t=2$, $e-t=3$, and $\min \Delta_{a_k} = 3$.
- **Figure**: `fig_gendroprigid.pdf` is unchanged byte-for-byte from version `1.0.1` (SHA-256 `ee7a47a32a7dacc9665f7b9d7dda031ece265adc9073aebaaf7667adb1680fd6`).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25546716
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
