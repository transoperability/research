# Run record — version 1.0.0, 2 December 2026

Fresh unpack of `informatica-frame-stewart-p5-1.0.0.zip` into an empty folder.

| Step | Result | Time | Last line |
| --- | --- | --- | --- |
| shasum -a 256 -c SHA256SUMS | PASS |  | 13/13 OK; the file set equals the list |
| C1 verification/FrameStewartSoundness.lean | PASS | 1.1 s | 'FrameStewartSoundness.perm_preserves_valid_path' depends on axioms: [propext, Quot.sound] |
| C1 verification/verify_frame_stewart.py | PASS | 0.1 s | VERIFIED_OK preseal=b29f639788bd certs=28/28 p5_table_max_n=15 p5_max_n=14 D_5_14=63 p6_max_n=14 D_6_14=45 posctrl=13/13 |
| C2 verification/verify_frame_stewart.py | PASS | 0.1 s | VERIFIED_OK preseal=b29f639788bd certs=28/28 p5_table_max_n=15 p5_max_n=14 D_5_14=63 p6_max_n=14 D_6_14=45 posctrl=13/13 |
| C4 verification/verify_frame_stewart.py | PASS | 0.1 s | EXACT_LARGEST_DISK p5=1..10 p6=1..15 D_6_15=49 |
| tectonic main.tex | PASS |  | 0 warnings, 9 pages |
