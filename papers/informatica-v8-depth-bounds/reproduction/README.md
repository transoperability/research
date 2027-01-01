# Selection lower bounds from truncated comparison trees

Build paper/main.tex with Tectonic. The original submission and the typeset source differ in layout and bookmarks. Section 4.1 is proved in the paper. The Lean declarations and finite verifier have the narrower scope described in the appendix.

    shasum -a 256 -c SHA256SUMS
    lean -DwarningAsError=true proof_files/DepthWeightedSelectionLB.lean
    python3 -ISB verification/verify_v8_selection_v1.py
    python3 -ISBO verification/verify_v8_selection_v1.py

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25233310
