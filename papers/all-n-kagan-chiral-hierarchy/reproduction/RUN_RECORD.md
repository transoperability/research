# RUN_RECORD — All-n Conserved-Pool Chiral Amplification Envelope Hierarchy (Version 1.0.4)

- **Author:** Henry Chan Jung · `B2AGI · TRANSOPERABILITY` · www.transoperability.com · www.transoperability.org · ORCID `0009-0007-6512-3326`
- **Version:** `Version 1.0.4` (Theorem 5.1 corner MVT repair, exact identities & rational `ln 2` bound, direct Section 2 definition, header/metadata alignment, bibliography fixes, `CHANGELOG.md`)
- **Concept DOI:** `10.5281/zenodo.25604430` (previous Version 1.0.3: `10.5281/zenodo.25643001`)
- **Build Date (KST):** `2026-12-26`

## Build & Verification Checks

1. **PDF Compilation:**
   - Engine: `pdfTeX` (TeX Live, 3 passes, `-interaction=nonstopmode`)
   - Output: `paper/paper.pdf` — `6` pages, A4 (`595.276 x 841.89 pts`), `438432` bytes, SHA-256 `42e69a06704568953fc011ece58a9c8fdf0020b52140626c40ed72dfba26420c`
   - Source: `paper/paper.tex` — SHA-256 `8a10312144a4b3fca6607be73cdbaf3e750a3007b2cf4fcc1ce874b3ae60fa74`
   - Warnings/Errors: `0` Overfull hboxes, `0` Underfull hboxes, `0` undefined references, `0` LaTeX warnings, `0` errors
   - PDF Keywords: `chiral amplification, nonlinear effects, conserved pool, sum of squares, asymptotic scaling, exact rational verification`
2. **Exact Rational Python Verifiers:**
   - `verification/verify_all_n_kagan_oligomer_chiral_ceiling_addendum.py` — SHA-256 `eb9e3a68d5b6cd26bcc1651f3d546f5070bc4284f40c81fe07ed0e90b96968b7`: `-I -B -W error` and `-O` exit `0`, 0 stderr, 0-byte diff (`TOTAL_EXACT_CHECKS=2363`, `VERIFY_STATUS=PASS`), `--negative` exit `1`, `--bogus` exit `2`.
   - `verification/verify_ml4_refined_witnesses.py` — SHA-256 `106a168ab10bf5df786106b43b69d0d5c9534424181abfc155ccb7b3b55fe600`: `-I -B -W error` and `-O` exit `0`, 0 stderr, 0-byte diff (`ML4_REFINED_WITNESS_STATUS=PASS checks=6`), `--negative` exit `1`, `--bogus` exit `2`.
   - `verification/verify_monomer_dimer.py` — SHA-256 `a81de332e20651c7c18fd35ba64d072f10324fc1cf0052f3e1655c37fde33260`: `-I -B -W error` and `-O` exit `0`, 0 stderr, 0-byte diff (`PY_VERIFY_STATUS=PASS positive_checks=162 negative_checks=30 examined=192 EXPECTED=192`), `--negative` exit `1`, `--bogus` exit `2`.
   - Auxiliary exact rational check (standalone Python script during build): confirmed `Q_n - P_n` and `P_n - e Q_n` identities, `ln 2 < 53056/76545 + 1/78732 = 1910051/2755620 < 17/23`, monotonicity of `j/(2^(j-2)+1)` for `j >= 7`, and corner MVT inequality `Q_n <= n(1+e)^(n-1) <= n^(3/2)` at `n = 100, 1000, 10000`.
3. **C Companion Verifier (`verification/verify_monomer_dimer.c`):**
   - SHA-256: `907be6903615c145a8f01f5f9ce430787e91661f1343d350b366fc4494b857fb`
   - Compiled cleanly with `gcc -std=c99 -O3 -Wall -Wextra -Werror`
   - Result: `C_VERIFY_STATUS=PASS alet_checks=26 ceil_checks=100 wit_checks=17 mon_checks=20 fails=0`
4. **Lean 4 Companion Files (bundled verbatim, not re-run in this build container):**
   - `verification/AllNKaganOligomerChiralCeilingAddendum.lean` — SHA-256 `f0868e4f6b562a3f6aaafff2703dee5a23de1f903a5c00f4a52dddebf346eead` (12 lemmas)
   - `verification/MonomerDimerPhaseCeilings.lean` — SHA-256 `4e5000606989ab365b3d7f0ac74f5aaa8c6cd30bec0af79d3381a2881bd7da40`
5. **Archive Hygiene:**
   - Single root `SHA256SUMS`, single neutral top-level folder `all-n-kagan-chiral-hierarchy-1.0.4/`, no `__pycache__`, byte-identical standalone PDF.
   - Exact house author block (`www.transoperability.com · www.transoperability.org`, no `\nolinkurl`, no self/unminted DOI on page 1) and canonical AI-use disclosure verified in `paper/paper.tex`.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25645651
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
