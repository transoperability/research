# Run record — version 1.0.0, 1 December 2026

Fresh unpack of `historia-enoch-dating-resolution-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 11/11 OK; the file set equals the list |
| C1 proof_files/EnochHullResolution.lean | PASS | 2.2 s | 'EnochHullResolution.temple_scroll_11Q19_outside_hull' depends on axioms: [propext, Quot.sound] |
| C2 verification/verify_historia_enoch_v1.py | PASS | 4.2 s | ENOCH_VERIFIED rows=159 train_ms=24 test_scrolls=135 out20d=135 farkas_int=135 train_false_pos=0 loo_mae=41.50  |
| tectonic main.tex | PASS |  | 0 warnings, 13 pages |
