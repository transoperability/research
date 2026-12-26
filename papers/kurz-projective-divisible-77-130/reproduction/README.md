# Reproduction archive

Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326

Both Python logs are compared byte for byte with fresh output. The two Lean files use Lean 4.35.0 core.

From the extracted archive root, begin with `shasum -a 256 -c SHA256SUMS`.

## Replays

C1 verification/KurzV01N77AllK.lean

~~~sh
lean -DwarningAsError=true verification/KurzV01N77AllK.lean
~~~

Lean: length-130 arithmetic

~~~sh
lean -DwarningAsError=true verification/BinaryLength130.lean
~~~

C1 verification/VOILA2_V01_KURZ_DIVISIBLE_20261208/verify_v01_kurz_n77_and_n130_k9.py

~~~sh
set -e; log=$(mktemp); trap 'rm -f "$log"' EXIT; python3 -I -B verification/VOILA2_V01_KURZ_DIVISIBLE_20261208/verify_v01_kurz_n77_and_n130_k9.py > "$log"; cmp "$log" witnesses/RUN_verify_v01_kurz_n77_and_n130_k9.log; cat "$log"
~~~

C2 verification/independent_recheck_v01/v01b_independent.py

~~~sh
set -e; log=$(mktemp); trap 'rm -f "$log"' EXIT; python3 -I -B verification/independent_recheck_v01/v01b_independent.py > "$log"; cmp "$log" witnesses/RUN_v01b_independent.log; cat "$log"
~~~
