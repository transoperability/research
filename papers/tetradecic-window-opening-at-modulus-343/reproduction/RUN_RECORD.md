# Run Record — MOD328256967394537077627-TETRADECIC (v1.0.4)

- Date: 2026-12-25
- Concept DOI: doi:10.5281/zenodo.25441546
- Previous version DOI (v1.0.3): doi:10.5281/zenodo.25601665
- Companion window DOI (h=42, v1.0.1): doi:10.5281/zenodo.25511280
- Revision basis: post-release review of v1.0.3 (Table 1 T_k and Q(sigma) definitions fixed; Legendre/Kummer valuation attribution; companion42 bibliography entry; N=400 direct series verification of y_366/y_367/y_368; d_42 definition and m_base=122 unification; explicit BS1-B2e2 mod 3^45 check; strict CLI with --negative 3 mutations and invalid-arg exit 2; Section 5 finite-certificate vs unproved-evaluator scoping; Open Question 3 higher-order/prime-modulus caveats; house block and metadata cleanup)
- PDF: `paper/main.pdf` (4 pages, SHA-256: `ea171f10c726b9ebecf3334c35922e80928f2aa2757326359c528590f210c5ab`)
- Verifier: `verification/verify_mod328256967394537077627_tetradecic.py` (SHA-256: `9f78c04fff8aceba8c753d51789865e29f49593f0ed4335e38ef67750895f5d0`)
- AST imports: `['fractions:Fraction', 'math', 'sys']`, `FLOATS=0`, `ASSERTS=0`
- Dual-mode replay: `python3 -I -B` vs `python3 -I -B -O`, exit `0`, `DIFF_BYTES=0`, `passed=79 failed=0`, stdout SHA-256 `eb455ca5baee767c3dc443502caca21567b97652594d466e946b4adf2cc62d12`
- Negative control: `python3 -I -B verification/verify_mod328256967394537077627_tetradecic.py --negative`, exit `1`, `passed=76 failed=3` (`c14_u3`, `tridecic_only_mismatches`, `y_366`)
- Invalid CLI: `--bogus`, `-x`, `--help` each print usage to `stderr` and exit `2`

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25628518
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
