# A twelve-argument compact semi-stable framework without stable extensions

A twelve-argument compact semi-stable example and certificates for specified comparisons and size-restricted obstructions. The global intersection question stays open.

## Replay

From the extracted directory, check `shasum -a 256 -c SHA256SUMS` and run the following commands. Optional solver-dependent steps require the tools shown.

- `python3 -I -B verification/semantics/af_witness_check.py verification/compact_example/witness_Z3.json`
- `python3 -I -B verification/semantics/af_witness_check.py verification/compact_example/witness_Z3.json 120,184,312,2615,1583,3103,261,67,134,1040,2080,520`
- `drat-trim verification/gadget/final_S2.cnf verification/gadget/final_S2.drat`
- `drat-trim verification/size_one/final_S1.cnf verification/size_one/final_S1.drat`

Formal checks use Lean 4.35.0 and a built Mathlib project where required. Check these files separately:
- `verification/CompactAFSem12Inf.lean`
- `verification/BaumannV02bLemmaG.lean`

## Reference

https://www.sciencedirect.com/science/article/pii/S0004370216301102
