# Run Record — Design Dichotomies and Small-Support Bounds (v1.0.5)

- Date: January 2, 2027
- Version: 1.0.5 (post-release review repair)
- Concept DOI: 10.5281/zenodo.25452534
- `main.pdf`: 135225 bytes, 7 pages, A4 (595.276 x 841.89 pts)
- `main.pdf` SHA-256: `8b1a95d3ae140297dbd3967245103f98eb5ca545356c90aa8a53f47c8905d2d2`
- `main.tex` SHA-256: `6c11497ff3a96a8b901e603529ea9e145a2782b2b0a8c9e1a59da56e7c104ff9`

## Verifier 1: `verify_tardos_persuasion_structure_and_design_dichotomy_addendum.py`
- SHA-256: `618e933ca7a902aad9b1e88fa1cf784dadc42195b09c4c863c1cb0a02610d5cd` (unchanged since v1.0.4)
- Commands: `python3 -I -B` and `python3 -I -B -O` -> both exit 0, byte-identical stdout
- Stdout SHA-256: `9db1e5f87da80a63bce888f4dc4c64b8e85d79f98fd08468be468e4eb0899ea1`
- Output: `VERIFICATION_STATUS=PASS checks=695 expected=695`

## Verifier 2: `verify_tardos_fibonacci.py`
- SHA-256: `65e5b09e35f55c07a072046ccc4860770ff8e031a82f3caad2c693ee729bdd6f` (unchanged since v1.0.4)
- Commands: `python3 -I -B` and `python3 -I -B -O` -> both exit 0, byte-identical stdout
- Stdout SHA-256: `060f3d8c42c36548b1ca3d6f3eb99eeb0d504d8f3365d06a37fa4127afaadf3e`
- Output: `positive control=4 REJECTED=3 N11_RATIO=29_23 TOP_CONV=1114679_883951 PY_VERIFY_STATUS=PASS checks=7_7`

## Archived Lean 4 Files (unchanged since v1.0.0; not re-compiled for v1.0.5)
- `TardosPersuasionStructureAndDesignDichotomyAddendum.lean`
- `TardosFibonacciRecord.lean`

## Release build

- Released version: 1.0.5, https://doi.org/10.5281/zenodo.25874543
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file main.pdf was typeset again with its DOI: 135225 bytes, SHA-256 8b1a95d3ae140297dbd3967245103f98eb5ca545356c90aa8a53f47c8905d2d2. SHA256SUMS lists the deposited bytes.
