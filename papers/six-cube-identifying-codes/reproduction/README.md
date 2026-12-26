# Six-cube identifying codes

Version 1.0.4-rc1 · Henry Chan Jung · B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea · 14 December 2026

The manuscript and this companion archive use vertices 0 through 63 in
binary order. The Python entry points require Python 3.10+ and fail on a
manifest mismatch. Run the commands from the unpacked directory.

| Claim in the manuscript | Evidence | Command |
| --- | --- | --- |
| Theorem 1, local identifying upper bound 14 | Explicit witness, checked on 64 vertices and 192 edges | `python3 replay.py quick` or `python3 replay.py lean` |
| Theorem 1, local identifying lower bound 14 | Component argument plus 23 second-path checks at size 12 and eight rows across Tables 1–2 at size 13 | `python3 replay.py quick` |
| Theorem 1, local identifying lower bound 14, certificate route | DRAT refutation at budget 13 with the single unit x0 = 1; no case analysis | `python3 replay.py drat --case lid13` |
| Theorem 1, older alternate local identifying lower bound | Two exhaustive symmetry branches with VeriPB refutations | `python3 replay.py pb` |
| Theorem 1, locating-dominating upper bound 16 | Explicit witness, checked on 64 vertices and all 48 noncodeword records | `python3 replay.py quick` or `python3 replay.py lean` |
| Theorem 1, locating-dominating lower bound 16 (published) | Honkala, Laihonen and Ranto, Theorem 15; independently, a DRAT refutation at budget 15 with x0 = 1 | Published inequality, or `python3 replay.py drat --case ld15` |
| Optimal cover extension | One optimum 12-word cover extends to an optimum 14-word local identifying code | `python3 replay.py quick` or `python3 replay.py lean` |
| Theorem 2, no isolated codeword in any optimal local identifying code | DRAT refutation for an isolated codeword at 0 at budget 14 | `python3 replay.py drat --case lid14-isolated` |
| Theorem 2, independence of every optimal locating-dominating code | DRAT refutation for an edge at budget 16 | `python3 replay.py drat --case ld16-edge --proof /path/to/ld16-edge.drat.xz` |

`quick` verifies five 14-word witnesses, five 16-word witnesses and the
earlier 18-word construction (`codes/ld18_ranto2007.txt`: the
construction of Honkala, Laihonen and Ranto 2004, Theorem 13, with n = 5
and K(5,2) = 2, as restated in Ranto's 2007 thesis, Theorem 7.4). It also checks the 15-word local
identifying construction as printed in Herva, Laihonen and Lehtilä,
Proposition 2.9 and the example that extends a 12-word optimal cover
to an optimal 14-word local identifying code. The finite checks apply the case reduction in the
manuscript. `anchors` repeats the size-13 check for every first component,
without normalizing by symmetry.

`lean` uses Lean 4.35.0, pinned in `lean-toolchain`. The Lean files
prove the Boolean predicates of the concrete witnesses and the edge
counts of the extension using `decide`. The printed axiom result is `propext`. The lower bounds
use the component argument, the cited theorem, and the certificate
checkers indicated above.

`encoding` needs only the Python standard library. It rebuilds all coverage,
separation, cardinality and symmetry rows from Hamming distances and
compares clause or row multisets. `pb` requires VeriPB 2.3.0, which is not on PyPI; install it with
`pip install git+https://gitlab.com/MIAOresearch/software/VeriPB.git@2.3.0`.
Both PB branches are needed for this older alternate route.
Version 2.3.0 may emit a warning about skipping deletion checks.
`drat` needs `drat-trim`, whose output must contain `s VERIFIED`.
Pass `--checker /path/to/tool` to name a binary outside your PATH.

The `lean`, `pb` and `drat` modes check the hashes, unpack the proof into
`--out` and print the external command; run that command to complete the check.

The proofs for `lid13`, `lid14-isolated` and `ld15` are in this
archive. The proof for `ld16-edge` (120 MB compressed) is too large and
is published as a companion file, `ld16-edge.drat.xz`, with version 1.0.3
(https://doi.org/10.5281/zenodo.25141118); it is unchanged and is matched by
compressed and decompressed SHA-256 values in
`certificates/ld16-edge.sha256`. Allow about 1 GB of temporary disk
space for that run and about 2 GB for `ld15`. The quick checks take under a second on
the authoring host, and the PB replay and full-anchor pass can take
tens of seconds. These times depend on the machine.

`tectonic main.tex` rebuilds the manuscript. The archive contains
verification inputs for the six-cube only.

## Changes in 1.0.4-rc1

Revised the abstract, Section 1, Section 7, and bibliography to cite the
earlier 11 October 2026 GPT-6 Astra research project manuscript on Q6
local 1-identifying codes (`M^L(6) = 14`) and explicitly distinguish the
13 October 2026 Exact Hypercube Codes Project draft on Q7 (`M^L(7) = 24`).
Fixed an overfull line in Section 3. Proof files, Lean witness checks,
and Python verification scripts are unchanged from version 1.0.3.

## Changes in 1.0.3

Section 4 gives a counting proof that every minimum locating-dominating
code has eight words of each parity. The independence statement in
Section 5 still uses a certificate. Proof files and verification code
are unchanged from version 1.0.2 (https://doi.org/10.5281/zenodo.24987448).
The external companion remains separate. RUN_RECORD describes previous
runs. A new run of the large certificates or Lean is not claimed here.

B2AGI, Transoperability, Theory of Transoperability, ToT

https://www.transoperability.com/ and https://www.transoperability.org/

Previous version, which holds the companion proof file: https://doi.org/10.5281/zenodo.25141118

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25637464
