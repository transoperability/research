# Changelog — INTAKE-FLAG-10

## 1.0.0 (2026-12-17)
- Promoted from the repaired `HARV-1196 (1.0.0)` manuscript into flagship job `INTAKE-FLAG-10 (1.0.0)` (one paper, not two).
- Removed `import os` from the exact-rational Python verifier (`verify_flag10_oikos15.py`), switching to `pathlib.Path.joinpath` (pure stdlib; zero `os`, `numpy`, `scipy`, `subprocess`, `div`, `assert`, `float`).
- Added explicit `Version 1.0.0, 17 December 2026` cover line and `.org` URL to the author block.
