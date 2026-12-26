# Predictions recorded before the computation

This file documents the research process; it is not part of any proof. The theorems rest only on the arguments, the explicit codes and the certificates listed in CLAIM_STATUS.md.

## The record
- Written and hashed on 22 November 2026 at 15:51:58 KST, before any search for new codes on Q6.
- SHA-256 of the original record: `a96e6c4a48703ae1af767431757bc1ac3481e6ee89d7d7da4e1adda3910a5ff1`.
- The original record (in Korean) is kept by the author and is available on request; its hash can be checked against the value above.
- This is an internal hash record, not a third-party or blockchain timestamp.

## Order of events (22 November 2026, KST, local file times)
| Time | Event |
| --- | --- |
| before 15:51 | Literature read (Herva–Laihonen–Lehtilä 2024, Honkala–Laihonen–Ranto 2004, Duong 2026); the published 15-word and 18-word codes replayed. No search on Q6. |
| 15:51:58 | Predictions recorded and hashed. |
| 15:52:43 | First search on Q6 started (14 codewords, local identification). |
| 15:56 | First result: a 14-word local identifying code. |
| later that day | Exclusion of 13 words, the shape check at 14, and the locating-dominating results, each with certificates. |

## The two predictions, as recorded (translated)
1. **Value.** M^L(6) = 14. Falsified if the exact value is 12, 13 or 15. Counts as a hit only if a 14-word code is found and every code of size at most 13 is excluded.
2. **Shape.** At the exact value k*, a model that forces an isolated codeword at the origin is unsatisfiable, i.e. no minimum local identifying code has an isolated codeword. Falsified by any minimum code with an isolated codeword.

**Reason recorded with them.** Two adjacent records are separated only by a third record seen from one side. For an isolated codeword, other codewords must play that role for all six of its neighbours, so each neighbour is covered at least twice and the codeword's share is at most 4, below the average 16/3 that a 12-word code would need.
This is a heuristic. At 14 words the average needed is 64/14 ≈ 4.57, still above 4, so it points the same way, but it proves nothing; the shape prediction was not derived from it. The value 14 was an informed guess inside the known range 12–15.

## Outcome
| Prediction | Result | Evidence |
| --- | --- | --- |
| M^L(6) = 14 | holds | Theorem 1: explicit 14-word codes; exclusion of 13 words by the component argument and finite checks, and independently by a DRAT refutation (`certificates/lid13-anchored`) and by VeriPB |
| no isolated codeword at 14 | holds | Theorem 2: DRAT refutation of the forced isolated codeword (`certificates/lid14-isolated`) |

**Scope.** The shape is tied to the value: in Q4 (M^L(4) = 6) some minimum codes have an isolated codeword, and every minimum locating-dominating code of Q6 consists of isolated codewords only. No general law is claimed.
