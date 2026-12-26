# RUN_RECORD — Analytical Theory of Multiphase Chiral Deracemization (Version 1.0.3)

- **Author:** Henry Chan Jung · `B2AGI · TRANSOPERABILITY` · www.transoperability.com · www.transoperability.org · ORCID `0009-0007-6512-3326`
- **Version:** `Version 1.0.3` (delta algebraic repair and trailing-page layout polish over Version 1.0.2)
- **Primary Anchor:** Zeyu Jia, Anlin Gong, and Bingmei Wu, *Symmetry-Induced Conservation Laws, Three-Channel Attribution, and Solid-Phase Recycling in Prebiotic Enantiomeric Excess Amplification*, arXiv:2611.10725v2 (November 2026)
- **Build Date (UTC):** `2026-12-25` (`2026-12-26 KST`)
- **Concept DOI:** `10.5281/zenodo.25604390` (prior Version 1.0.1: `10.5281/zenodo.25604391`)

## Delta Changes Applied (1.0.2 → 1.0.3)

1. **Theorem 4.1 proof (`u_pole^2 - u_min^2`):** Restored the missing positive term `2 k_hr x_L x_D (x_L - x_D)` in the numerator and factored cleanly via `x_L + x_D = 1` as `(x_L - x_D)(2 k_hr x_L x_D + f_ex) / [x_L^2 (2 x_L k_hr + f_ex)] > 0`. Split the displayed equations across two lines (`align*`) to eliminate horizontal overfull.
2. **Layout & header polish:** Adjusted geometry margin from `2.2cm` to `1.95cm` so the bibliography fits cleanly on page 8 (eliminating the sparse 4-entry trailing page 9). Updated header block to show both full URLs (`www.transoperability.com` · `www.transoperability.org`), removed `\nolinkurl`, bumped version to `Version 1.0.3 · December 26, 2026`.
3. **Comment hygiene:** Standardized internal comment/failure labels to `CHECK-` in `verification/verify_soai_ribo_exact.py` (no math or output token changes).

## Build & Verification Checks

1. **PDF Compilation:**
   - Engine: `pdfTeX 3.141592653-2.6-1.40.24` (TeX Live, 3 passes, `-interaction=nonstopmode -halt-on-error`)
   - Output: `paper/paper.pdf` — `8` pages, A4, `386,372` bytes, SHA-256 `2915d29c3b3b4846ada84c7870bdd7bcef04e988017bab10f1e57a50537fccef`
   - Source: `paper/paper.tex` — SHA-256 `482e976d91e0638e63cbc1e060fa6f252d3e5dccc2b98dd6d6ba15b480919873`
   - Warnings/Errors: `0` Overfull hboxes, `0` undefined references, `0` hyperref warnings, `0` LaTeX errors
   - PDF Keywords: `chiral amplification, deracemization, wet-dry cycling, Soai reaction, Kagan dimer reservoir, nonlinear dynamics, exact rational verification`
2. **Primary Exact Rational Python Verification (`verification/verify_multiphase_chiral_deracemization_and_wetdry_addendum.py`):**
   - SHA-256: `dbe4e29f16d033341ad3c07d3b47c6e018174a24ca273c831a1e1602318f367c`
   - `python3 -I -B -W error`: `VERIFICATION_STATUS=PASS checks=477 expected=477` (exit `0`, 0 bytes stderr)
   - `python3 -I -B -O -W error`: `VERIFICATION_STATUS=PASS checks=477 expected=477` (exit `0`, 0-byte diff vs `-I -B`)
   - `--negative`: exit `1` (`NEGATIVE_MODE_EXPECTED_REJECTION: 3/3 adversarial counterexamples rejected.`)
   - `--bogus`: exit `1` (`VERIFY_FAIL: Unknown argument: --bogus`)
   - Scope note: these 477 checks verify finite grids, numerical brackets, 5-step Euler checks, and Jacobian identities rather than analytic proofs.
3. **Secondary Exact Rational Python Verification (`verification/verify_soai_ribo_exact.py`):**
   - SHA-256: `d6cba0a51694457383cf454adbc1c2f7f058999ae21e77670867c1b00e23dab8`
   - `python3 -I -B -W error`: `PY_VERIFY_STATUS=PASS pos=4_4 neg=3_3 checks=7_7` (exit `0`, 0 bytes stderr)
   - `python3 -I -B -O -W error`: `PY_VERIFY_STATUS=PASS pos=4_4 neg=3_3 checks=7_7` (exit `0`, 0-byte diff vs `-I -B`)
   - `--negative`: exit `1` (`NEGATIVE_MODE_EXPECTED_REJECTION: 3/3 adversarial controls rejected.`)
   - `--bogus`: exit `2` (`usage: verify_soai_ribo_exact.py [--negative]`)
4. **C Companion Verifier (`verification/verify_soai_ribo_exact.c`):**
   - SHA-256: `2ffab2d774c206259c6dec89b7a5b3858b22bd50d91f05d38ee01fcb37c87913`
   - Compile: `gcc -std=c99 -O3 -Wall -Wextra -Werror` (exit `0`)
   - Result: `C_STUDY01 alpha6_ee=928708781 alpha6_yhom=818978692 alpha10p7_yhom=852162552 alpha50_yhom=680458314 alpha1e5_yhom=56897517 max_res6=4` / `C_VERIFY_STATUS=PASS checks=6 fails=0`
5. **Lean 4 Companion Files (bundled verbatim, not re-run in this build container):**
   - `verification/MultiphaseChiralDeracemizationAndWetDryAddendum.lean` — SHA-256 `f5d71a0c3e916f1b1dcb99ad946e15084e843a7f79978931b297357476471f56` (12 lemmas for cleared-denominator polynomial identities and sign inequalities; analytic steps are proved/sketched in the paper text)
   - `verification/SoaiRiboExactYieldAndBifurcation.lean` — SHA-256 `37ce1e6fea93ae11ea91e76df450d7e5420f275f58f76966551d4e4ccc530a38` (11 lemmas)
6. **Canonical AI Disclosure & Cleanliness:**
   - Exact house author block and fixed AI-use disclosure verified in `paper/paper.tex`.
   - Zero internal seat/team/notice tokens in public files or archive filenames.

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25642910
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
