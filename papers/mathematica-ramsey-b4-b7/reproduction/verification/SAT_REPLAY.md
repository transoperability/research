# Optional SAT/DRAT replay (22 formulas)

The archive replay does not need this step. It needs `kissat` and `drat-trim` on `PATH`. Save the script below as `run_sat.sh` in the unpacked archive root and run `sh run_sat.sh`. It runs `verification/verify_ramsey_b4_b7_v1.py --sat`, which prints the 22 DIMACS formulas. It then solves each with `kissat --plain` and checks every proof with drat-trim. A successful run prints `ALL 22 SAT/DRAT CHECKS PASSED`.

```sh
# Optional SAT/DRAT replay for the 22 formulas of verify_ramsey_b4_b7_v1.py.
# Needs kissat and drat-trim on PATH. Run from the unpacked archive root:
#   sh run_sat.sh
set -eu
command -v kissat >/dev/null || { echo "kissat not found on PATH"; exit 2; }
command -v drat-trim >/dev/null || { echo "drat-trim not found on PATH"; exit 2; }
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT
python3 -I -B -O verification/verify_ramsey_b4_b7_v1.py --sat > "$D/all.txt"
awk -v d="$D" '/^c BEGIN /{n++; f=sprintf("%s/f%02d.cnf",d,n); sub(/^c BEGIN /,""); print > (d "/f" sprintf("%02d",n) ".label"); next}
               /^c END /{f=""; next} f!=""{print > f}' "$D/all.txt"
n=0
for f in "$D"/f*.cnf; do
  l=$(cat "${f%.cnf}.label")
  kissat --plain -q "$f" "$f.drat" > "$f.out" 2>&1 || true
  grep -q "^s UNSATISFIABLE" "$f.out" || { echo "FAIL $l: expected UNSAT"; exit 1; }
  drat-trim "$f" "$f.drat" > "$f.chk" 2>&1 || true
  grep -q "s VERIFIED" "$f.chk" || { echo "FAIL $l: drat-trim did not verify"; exit 1; }
  echo "  [PASS] $l: DRAT_VERIFIED"; n=$((n+1))
done
[ "$n" -eq 22 ] || { echo "FAIL: $n formulas, expected 22"; exit 1; }
echo "ALL 22 SAT/DRAT CHECKS PASSED"
```
