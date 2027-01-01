# Verification of version 1.0.2

Python gave identical output in both modes (223 checks, no failures). Lean 4.35.0 checked the declarations documented in the proof notes. SHA256SUMS covers every other file in the archive.

    python3 -ISB verification/verify_multiplane_lensing_20261203.py
    python3 -ISBO verification/verify_multiplane_lensing_20261203.py
    lean -DwarningAsError=true verification/MultiplaneLensingBound.lean
