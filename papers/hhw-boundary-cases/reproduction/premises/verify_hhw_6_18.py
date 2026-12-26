"""Verify both finite lower bounds and instantiate Leu (2008), Theorem 3.4.

Use noiseless adaptive OR tests, exactly d bad items, and worst-case tests until
identification. See Section 1 of the paper for the two monotonicity arguments and upper bounds.
"""
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

from check_states import verify_file


def main():
    verify_file(BASE / "prior_5_15_full.states.gz", 5, 15, 13, 15)
    verify_file(BASE / "positive3_5_17.states.gz", 5, 17, 13, 3)
    print("M(5,15)=14 by its lower certificate and individual testing.")
    print("M(5,17)>=15: first pool of size 1/2 has a negative child containing (5,15); "
          "first pool of size >=3 has a positive child containing the certified 3-pool state.")
    print("M(5,17)<=15 by Leu Proposition 3.8; hence M(6,18)=17 by Leu Theorem 3.4.")


if __name__ == "__main__":
    main()
