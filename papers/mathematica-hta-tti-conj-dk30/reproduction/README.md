# Centroid branch majorization and the thirty-term transmission gap in trees (Version 1.0.2)

Reproducible pure-integer verification and LaTeX source for Tamura--Palacios--Petojevic Conjecture 7.2 at $k=30$ ($60 \le n \le 175$), Concept DOI `doi:10.5281/zenodo.25412531` (prior $k=3$ baseline: `doi:10.5281/zenodo.24985234`).

## Verification

Fast certificate and boundary check (< 1 s):

```bash
python3 -I -B verification/verify_hta_dk30.py
```

Full exhaustive partition and multi-level $(d, c_1)$ search with exact unbounded-knapsack upper bounds for $r_2 > c_1$ (multi-minute runtime on a single CPU core; matches `verification/expected.txt`, 4,388,520 checks, 0 failures; 900,063 internal prunings, 20,320 leaves, 8,645 tight with last tight order $n = 167$, decoupled 4,798 + disjoint 1,029 + coupled 2,818, 1,762 tight three-branch configurations, worst margin $-1$):

```bash
python3 -I -B verification/exhaustive_search_dk30.py
```

## Use of AI Tools
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Previous published version (1.0.1): https://doi.org/10.5281/zenodo.25515157

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552835
