# Reproduce

From the archive root: `shasum -a 256 -c SHA256SUMS`.

Run `python3 -B evidence/check_light.py` from the root to check the evidence index and recalculate the 231 direct bounds using Python 3.10 or later. The [50/57 instructions](evidence/parity-50-57/README.md) replay all 37 leaves and test a missing and a duplicate leaf. The [quotient instructions](evidence/quotient/README.md) regenerate the class list.

For Lean, use Lean 4.35.0 (elan). The included `lean-toolchain` and `lake-manifest.json` pin the toolchain, Mathlib v4.35.0 and the dependency revisions. From `lean/`, obtain the Mathlib cache with `lake exe cache get` if needed, and use:

| Scope | Command |
| --- | --- |
| Main reduction and global cut | `lake build Warp.K10.Final` |
| Standalone arithmetic/statement file | `lake env lean Statements.lean` |
| 231 embedded direct certificates (optional, larger) | `lake build Warp.K10.MipAll.MipCerts` |

To inspect dependencies, use a temporary Lean file containing `import Warp.K10.Final` and `#print axioms Warp.K10.statement108_final`; then run `lake env lean` on that file. For the direct certificates use `import Warp.K10.MipAll.MipCerts` and `#print axioms Warp.K10.Mip.allCerts_exclude`.

Mathlib setup may require network access. The manuscript builds with `tectonic main.tex` from `paper/`. The [verification record](RUN_RECORD.md) describes the scope of each check. See [the companion inventory](evidence/COMPANION.md) for the detached collection.
