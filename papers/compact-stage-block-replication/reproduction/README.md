# Replicating the seven-argument stage family

Run shasum -a 256 -c SHA256SUMS from the root. The Lean source differs from the baseline only in its opening comment. Lean 4.35.0 checks the five statements of Theorem 1. Theorem 2 on arbitrary nonempty blocks and the family count has a mathematical proof in the paper.

    lean -DwarningAsError=true proof_files/CompactAFStg7Inf.lean

Build paper/main.tex with Tectonic on a system with Menlo, or substitute a local Unicode monospace font for the listings.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25508965
