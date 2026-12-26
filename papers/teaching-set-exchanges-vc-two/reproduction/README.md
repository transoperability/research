# Reproduction

Check the archive with `shasum -a 256 -c SHA256SUMS`. Then run `python3 -I -B verification/verify.py` from the unpacked archive root.

Use Lean 4.35.0 to check the formal proofs.

`lean -DwarningAsError=true verification/TeachingExchanges.lean`
