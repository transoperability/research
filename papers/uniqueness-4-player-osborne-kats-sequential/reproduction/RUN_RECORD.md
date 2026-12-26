# Verification Run Record

**Package:** Uniqueness of the 4-Player Osborne–Kats Sequential Electoral Competition Game Across All Symmetric Log-Concave Voter Distributions (v1.0.1, 2026-12-21)

## Dual-Mode Exact Rational Verification

Commands executed:
```bash
python3 -I -B verification/verify_symmetric_logconcave_osborne4_addendum.py
python3 -I -B -O verification/verify_symmetric_logconcave_osborne4_addendum.py
```

Result:
- Exit codes: `0 / 0`
- Byte diff between standard and `-O` mode: `0`
- Stdout SHA-256: `6872ce91aa9a59d822973eea0c3cac2f6ba7861c1d38cc607866b97e883fda9d`
- Exact summary:
  - `SUITE1_UNIFORM_COMPLETE_CLOSURE=PASS`
  - `SUITE2_SYMMETRIC_LOGCONCAVE_6_FAMILIES=PASS`
  - `SUITE3_UNIVERSAL_QUARTILE_CUTOFF_MULTIMODAL=PASS`
  - `SUITE4_SHARPNESS_AND_ASYMMETRY_CONTRAST=PASS`
  - `TOTAL_EXACT_CHECKS=1313`
  - `VERIFY_STATUS=PASS`
- Adversarial negative controls: `3 / 3` aborted cleanly with exit code `1`.

## Sealed Source Digests

- `SymmetricLogConcaveOsborne4Addendum.lean`: `f8252f84a43c004e67badc9669e50074654072e63faba66f167f334c26b20353`
- `verify_symmetric_logconcave_osborne4_addendum.py`: `6f6ccb1067a2a9aa98d1dfa691a8c4d9e3ba2e902c00061965b8c7da1d106f46`

## Prior-Art Search Scope

- Searched indices: arXiv, OpenAlex, and Zenodo (2026-12-18).
- Finding: no prior result found in arXiv, OpenAlex, and Zenodo (searched 2026-12-18).
- Not queried: Google Scholar, Semantic Scholar, MathSciNet.

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25489300
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
