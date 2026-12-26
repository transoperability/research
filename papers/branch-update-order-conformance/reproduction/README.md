# Reversibility and update-order checks for branch transformations

## Replay

From the extracted archive root, using Python 3.9 or later and Lean 4.35.0:

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -I -B verification/verify_updates.py
lean -DwarningAsError=true verification/BranchUpdates.lean
~~~
