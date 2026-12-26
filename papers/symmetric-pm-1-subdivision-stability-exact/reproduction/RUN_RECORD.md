# Verification Run Record

- Command (standard): `python3 -I -B verification/verify.py` -> exit code 0
- Command (optimized): `python3 -I -B -O verification/verify.py` -> exit code 0
- Dual-mode stdout identical: YES
- Stdout SHA-256: `9aab6d8fe9820567877d929f328084aacf88b7cf8da07d39faf82dab5cc596c4`
- Total checks: 503
- Failures: 0
- Negative control (`--negative`): exit code 1 (triggered on T*: bw(T*_s)=3 < bw(T*)=4)
- Unknown flag (`--bogus`): exit code 2

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25648024
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
