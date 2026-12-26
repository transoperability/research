# Run Record

- Target modulus: `3^78 = 16423203268260658146231467800709255289`
- Reduced modulus: `3^75 = 608266787713357709119683992618861307`
- Window: pentacosic (`m = 25`), first level (`c_25 mod 3^75 = 2 * 3^74`)
- Shift-lifting block modulus: `B = 3^16 = 43046721` (exactness ceiling `v_3 = 79`)
- Verifier: `verification/verify_mod16423203268260658146231467800709255289_pentacosic.py`
- Mode: `python3 -I -B` vs `python3 -I -B -O`, read-only, pure stdlib (`fractions`, `math`, `sys`)
- Date: 2026-12-21

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25540463
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
