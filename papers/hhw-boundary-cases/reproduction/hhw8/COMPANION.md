# Evidence inventory for the d = 8 lower bound

The paper first establishes the d = 7 result. For d = 8 it uses two roots, U8 and V8, and a transfer from the seven-defective boundary. The light archive holds the first-test tables, the intermediate covers, small certificates, and a machine-readable [dependency and input index](DEPENDENCIES.json). The large JSON files are in the [certificate dataset](https://doi.org/10.5281/zenodo.24582508). Download the needed xz file and restore its original JSON basename as described in the dataset README. The index records each file's failure budget, exact normalized root, record count, size, SHA-256 and checker. `BASE` summarizes the possible small prerequisites used by the archived streams. A replay checks the actual external states in a stream.

| Obligation | Main replay or input | Dependencies to check |
| --- | --- | --- |
| Three numerical lower bounds | `verify.py premises` checks the added n14d3, n15d4 and n17d4 certificates | The small consumer accepts only recursive `auto` records and capacity `count` records. It rejects external numerical leaves. It checks the roots and budgets 9, 11 and 12, and matches representative queries by the count in each symmetry cell. |
| M(5,15), M(5,17), M(6,18) | `verify.py premises`; paper §1 | Two bundled finite certificates and the first-test and transfer arguments, including Leu's Theorem 3.4. |
| U7 and V7 | `verify.py d7` | Exact bundled DAGs at failure budget 15. Their certified lower bound 16 is reused in d = 8. The paper derives S7 and M(6,20) using its §2 reduction and the established smaller values. |
| U8, V8, U72−, U192−, U448+, V42+ | `verify.py quick`, `ASSEMBLY_v02.json`, `SUBPARENT_v01.json`, `U448_COVER.json` | Checks representatives, reply containment and the listed exact transports. The U72− to U192− transport is a strict inclusion. The last triangle representative uses C336. |
| V104+, V480+ | `verify.py quick`, `quotient_v01/` | The two small roots give 11,865 records without external numerical leaves. |
| Four main streams | L9, L72, U200, U9 | The listed certificate roots use failure budgets 16, 16, 17 and 17. Runtime leaf checks use lower bounds with the corresponding smaller families or the stated Leu results. |
| Streams explicitly used in intermediate obligations | U385, U384 and U129 for U72−; C1537 and C3584 for U448+; C336 for the triangle | Each stream has its own root, SHA-256, checker and annotation in the index. |
| Other retained supporting streams | U194 and C832 | Archived and indexed for optional case-by-case replay. These two files are outside the main dependency paths shown above. |
| Return to M(8,24) | Paper §§1–2 and §4; `PROOF_RETURN_v03.md` | The paper applies Leu's Theorem 3.4. The supplementary route links M(8,21), M(8,22), M(8,23) and M(7,22) to the original-root table. The independent pair lemma is in §3. |

For example, with Python 3.11+, NumPy 2.0+ for the light checks and a C++17 compiler:

```sh
python3 -B verify.py premises
python3 -B verify.py d7
python3 -B verify.py quick
python3 -B verify.py d8 --cert-dir /path/to/uncompressed-streams --case U8_L9_k16_auto.json
python3 -B verify.py d8 --cert-dir /path/to/uncompressed-streams --case U200_336pos16_auto.json
```

The first example is a main stream. The second is C336, a supporting stream used by the final triangle branch. `verify.py d8` checks the file bytes, expected root, record count, DAG and external embeddings for the selected file. The four main streams have 57,288,587 records and occupy 8,918,033,099 bytes. All twelve retained streams have 110,206,605 records and occupy 16,971,570,464 bytes before compression. The light checks and the file index alone cover the portable and linkage checks. To establish the streamed parts, use the listed replay commands with the corresponding stream files.

For the three small base certificates only, the format label in the header was made neutral. The record lines and roots are unchanged. Both the archive-original and packaged digests are recorded.
