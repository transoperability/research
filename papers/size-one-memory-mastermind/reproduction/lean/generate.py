"""Translate the checked JSON witnesses to declarative Lean inputs."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
tables = sorted((root.parent / "eight" / "certificates").glob("*.json"))
if len(tables) != 8:
    raise ValueError("Expected eight certificate tables")

out = [
    "import Model", "", "open Mastermind",
    "set_option maxHeartbeats 0", "set_option maxRecDepth 65536", "",
]
for path in tables:
    certificate = json.loads(path.read_text())
    pegs = certificate["p"]
    colours = certificate["c"]
    kind = certificate["kind"]
    budget = certificate["k"]
    identifier = f"{kind}_{pegs}_{colours}"
    first = int(certificate["first"], colours)
    moves = [
        f"({q}, {a}, {next_question})"
        for key, next_question in sorted(certificate["table"].items())
        for q, a in [tuple(map(int, key.split("|")))]
    ]
    out.extend([
        f"def {identifier} : Board where",
        f"  pegs := {pegs}",
        f"  colours := {colours}",
        f"  blackWhite := {str(kind == 'bw').lower()}",
        f"  budget := {budget}",
        f"  first := {first}", "  moves := #[",
        ",\n".join("    " + ", ".join(moves[i:i+8])
                   for i in range(0, len(moves), 8)),
        "  ]",
        f"theorem {identifier}_checks : boardChecks {identifier} = true := by native_decide",
        f"theorem {identifier}_wins (s : Nat) (hs : s < {colours}^{pegs}) :",
        f"    wins {identifier} (policy {identifier}) s {budget} {first} = true :=",
        f"  replay_is_total_on_board {identifier}_checks s hs",
        f"#print axioms {identifier}_wins", "",
    ])
(root / "Tables.lean").write_text("\n".join(out))
