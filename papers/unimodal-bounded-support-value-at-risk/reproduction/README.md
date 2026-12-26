# Unimodal Bounded-Support Value-at-Risk Envelopes with Fixed Mode and General Mean

- **Author**: Henry Chan Jung · B2AGI · TRANSOPERABILITY (`https://b2agi.com` · `https://transoperability.org`)
- **Version**: `1.0.0` (16 December 2026)
- **Keywords**: B2AGI, Transoperability, Theory of Transoperability, ToT, Value-at-Risk, Unimodal distributions, Moment envelopes

## Verification

From the unpacked archive root, run:

```bash
python3 -I -B verification/verify_release.py
python3 -I -B -O verification/verify_release.py
```

Expected output (identical under both modes):

```
UNIMODAL_VAR_GENMEAN_PASS l1=19/40 l2=1/2@45/76 u0=69/275 u1=4/13@17/50 u2=713/1760 u3=84811/147400@537/737 u4=353/440 vmin_refl=281/440 sym_gap=1/16 cvar_gap=13/160 neg_ctrl=3/3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25315107
