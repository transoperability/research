# Run record — version 1.0.0, 3 December 2026

Fresh unpack of `anthropos-metric-distortion-uniform2-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 10/10 OK; the file set equals the list |
| C2 verification/verify_distortion_20261202.py | PASS | 5.8 s | DISTORTION_PASS extremes=2 sep=(59/20vs1) plu_veto=24 bab_m3=(leaves=5066,splits=5065,bound=11/4) posctrl=1 ne |
| C3 verification/verify_distortion_20261202.py | PASS | 5.9 s | DISTORTION_PASS extremes=2 sep=(59/20vs1) plu_veto=24 bab_m3=(leaves=5066,splits=5065,bound=11/4) posctrl=1 ne |
| tectonic main.tex | PASS |  | 0 warnings, 5 pages |
