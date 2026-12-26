# Reproduction archive

Henry Chan Jung / B2AGI · TRANSOPERABILITY / transoperability.com · .org / ORCID 0009-0007-6512-3326
Keywords: B2AGI; Transoperability; Theory of Transoperability; ToT

## Replay

Run the commands below from the extracted archive root (replay verified in Python 3.11.2):

~~~sh
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/unit-arithmetic/verify_units.py > zauner-unit-output.txt
diff -u verification/unit-arithmetic/RUN_ZAUNER_V09.txt zauner-unit-output.txt
python3 -I -S -B -O -W error verification/unit-arithmetic/verify_units.py > zauner-unit-opt.txt
diff -u zauner-unit-output.txt zauner-unit-opt.txt
cat zauner-unit-output.txt && rm -f zauner-unit-output.txt zauner-unit-opt.txt
~~~

Concept DOI: https://doi.org/10.5281/zenodo.25001646 (previous public version 1.0.1: https://doi.org/10.5281/zenodo.25232106; 1.0.0: https://doi.org/10.5281/zenodo.25001647)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617245
