# Verification Run Record

**Package:** Exact Global Trisecant Classification, Countermonotone Identification, and Exponential Non-Identifiability in Finite Luce Mixtures (v1.0.0, 2026-12-18)

## Dual-Mode Exact Rational Verification

Commands executed:
```bash
python3 -I -B verification/verify_luce_mixture_trisecant_classification_addendum.py
python3 -I -B -O verification/verify_luce_mixture_trisecant_classification_addendum.py
```

Result:
- Exit codes: `0 / 0`
- Byte diff between standard and `-O` mode: `0`
- Stdout SHA-256: `f210a82f332a6cc960ce195c2558545fe4cefa449be0caed29947c7d74db6cf0`
- Exact summary:
  - `SUITE_1_COMPLETE_TRISECANT_CLASSIFICATION: 2352 PASS (counter=804, mid=358, up_val=214, lo_val=214, deg=666; upper_steep_invalid=48, lower_steep_invalid=48)`
  - `SUITE_2_EXPONENTIAL_2POWKM1_MULTIPLICITY: 150 PASS (K=2..5 total_distinct_mixtures=30)`
  - `SUITE_3_BIPARTITE_ZERO_PRIVATE_PAIR_AND_K3_BREAK: 10 PASS (P3, C4[e=4>K], K33[e=9>2K] equiv; K3 odd-cycle broken)`
  - `TOTAL_EXACT_CHECKS: 2512 / 2512 PASS`
- Adversarial negative controls: `3 / 3` aborted cleanly with exit code `1`.

## Sealed Source Digests

- `LuceMixtureTrisecantClassificationAddendum.lean`: `27a487766b727ad27e0cf8bf9e1273e051718dd44ea1db42d0f2a7cd30c7b02c`
- `verify_luce_mixture_trisecant_classification_addendum.py`: `be6f20ba1fd9cab583bfa427e270bfcc7eff5f01d222a821e48b7f8cb447816f`

## Prior-Art Search Scope

- Searched indices: arXiv, OpenAlex, and Zenodo (2026-12-18).
- Finding: no prior result found in arXiv, OpenAlex, and Zenodo (searched 2026-12-18).
- Not queried: Google Scholar, Semantic Scholar, MathSciNet.

## Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25406518
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
