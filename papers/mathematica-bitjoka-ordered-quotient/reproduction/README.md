# Reproduction archive

## Replay

Run from the archive root. The programs need Python 3.9 or newer and only the standard library.

- `python3 -I -B verification/verify_ordered_quotient.py`
- `python3 -I -B verification/verify_ordered_quotient_examples.py`

The two archival outputs are under `witnesses/`. Use `shasum -a 256 -c SHA256SUMS` to verify all files.
