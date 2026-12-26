# Reproducing the class-selection certificates

The paper states the family proofs and the scope of the finite certificates. Requirements are Python 3.9 or newer, a C++17 compiler for the direct matrix enumeration, and Lean 4.35 if checking the optional abstract lemmas. Run the following from the extracted directory.

    sh verify.sh

The script regenerates the matrix action, compares it byte-for-byte with the supplied action, regenerates three regular-set reports, checks the essential finite certificates, and runs the independent congruence checks. It also replays the four-family orthogonal check and the wider type A arithmetic controls. Python, the C++ compiler, and standard shell utilities suffice. The actual tables are needed only to regenerate the extracted extension maps.

## Regenerating the original extension fusions

Download the [CTblLib 1.3.11 upstream tarball](https://deb.debian.org/debian/pool/main/g/gap-ctbllib/gap-ctbllib_1.3.11.orig.tar.xz) and extract it. Archive SHA-256:

    f661b3c8366d70733c01d9bd9996f5969c912b54dcb730fc83eb2377c7a052d1

The source tables are ctoorth2.tbl and ctotwis2.tbl, with SHA-256 values:

    cf250c9b4ada37a8c8e5fc93570ba3c24c9cd9197baf8a646e568194de2afdce
    49c0e3404afeb49d17fa2be58ebcb6d8b8aca054313b7d8fa3d82d969e8d5b85

The extractor composes the order-two and order-three extensions into the full outer extension and checks agreement.

    mkdir -p regenerated
    python3 -I -B verification/d4_fusions.py /path/to/ctbllib-1.3.11/data regenerated
    for f in d4_fusion_certificate.json d4_2_action.json twisted_e6_2_action.json twisted_e6_2_fusion_certificate.json
    do
        cmp "regenerated/$f" "data/$f"
    done

Each fusion map lists one-based target table indices in input class order. The permutation action labels use one-based GAP class indices, while their generator arrays use zero-based indices into the class list. The order-three cycle orientation in the two S3 actions is fixed up to relabeling on each triple. The selected pair is regular for either orientation.

## Lean scope

    lean -DwarningAsError=true formal/StabilizerCascade.lean
    lean -DwarningAsError=true formal/OrbitTranslation.lean

The first file covers abstract block intersections, representative propagation and finite residual-stabilizer composition. The second contains a representative lemma for abelian actions and an ancillary translation lemma. The family-specific representation theory, the finite simple group classification, the extension tables, and the main theorem are handled by the written proof and the separate certificates in their stated scopes.

The paper builds with Tectonic or a standard LaTeX engine. The arXiv source uses no external figures or bibliography database.
