"""Read-only replay of bundled small evidence; large certificates are referenced by SHA."""
import json
import sys
from pathlib import Path

P = Path(__file__).resolve().parent
if str(P) not in sys.path:
    sys.path.insert(0, str(P))

import validate_table_v01 as table
from quotient_v01 import consume_quotient_v02 as q
from triangle_v01 import verify_map as tri_mod
from root_return_v01 import audit_root_return_v01 as root


def _require(cond, msg="verification failed"):
    if not cond:
        raise ValueError(msg)


def main():
    _require(table.check(json.loads((P / "ASSEMBLY_v02.json").read_text())), "assembly check failed")
    lower = q.verify(
        json.loads((P / "quotient_v01/quotient_lower_dag_v01.json").read_text()),
        json.loads((P / "quotient_v01/lower_roots_input_v01.json").read_text()),
    )
    tri_out = tri_mod.main()
    _require("PASS 204 informative classes; 10228 proof records; 1 open" in tri_out, "triangle header mismatch")
    _require("448 680 35049 53572" in tri_out, "triangle open class mismatch")
    base = json.loads((P / "root_return_v01/G619_upper_v01.json").read_text())
    b = root.replay_base(base)
    lift = root.replay_g720(base)
    cover = root.root_cover()
    _require((b["candidates"], lift["candidates"], lift["worst"]) == (19124, 58072, 18), "root return mismatch")
    _require(len(cover["rows"]) == 47, "root cover row count mismatch")
    full = json.loads((P / "CONSUMPTION_v03.json").read_text())
    _require(
        full["status"] == "PASS"
        and len(full["results"]) == 4
        and all(r["returncode"] == 0 for r in full["results"]),
        "CONSUMPTION_v03 status mismatch",
    )
    _require(json.loads((P / "TABLE_VALIDATION_v01.json").read_text())["status"] == "PASS", "TABLE_VALIDATION mismatch")
    _require(json.loads((P / "PRECHECK_ALL_LEAVES_v02.json").read_text())["status"] == "PASS", "PRECHECK mismatch")
    _require(json.loads((P / "OVERLAP2_RETEST_v01.json").read_text())["status"] == "PASS", "OVERLAP2 mismatch")
    print(json.dumps(dict(
        status="PASS",
        outer_representatives=223,
        lower=lower,
        triangle=tri_out.strip(),
        base=b["candidates"],
        lift=lift["candidates"],
        root47=True,
        large_certificate_full_replay=False,
        large_certificate_completion_records_checked=4,
    )))


if __name__ == "__main__":
    main()
