#!/usr/bin/env python3
"""Exact replay of weighted matching certificates on a fixed 20-point board."""
from functools import lru_cache
from itertools import combinations
from math import comb
from io import StringIO
from pathlib import Path

BOARD_SIZE = 20
BOARD = (1 << BOARD_SIZE) - 1

def encode(edge):
    return sum(1 << (v-1) for v in edge)

FORCE = encode(range(4, 9))

def cardinality(bits):
    return bin(bits).count("1")

class Board:
    def __init__(self, four_cover):
        self.edges = []
        for edge in combinations(range(1, BOARD_SIZE+1), 5):
            if four_cover:
                allowed = sum(v <= 4 for v in edge) == 1
            else:
                allowed = any(v < 4*j for j,v in enumerate(edge, 1))
            if allowed:
                self.edges.append(edge)
        self.ids = {encode(edge):i for i,edge in enumerate(self.edges)}
        self.all = (1 << len(self.edges)) - 1
        width = (len(self.edges)+7)//8
        coords = [[bytearray(width) for _ in range(BOARD_SIZE+1)] for _ in range(5)]
        groups = [bytearray(width) for _ in range(6)]
        for i,edge in enumerate(self.edges):
            bit = 1 << (i%8)
            for rank,value in enumerate(edge):
                coords[rank][value][i//8] |= bit
            suffix = 0
            for rank in range(4,-1,-1):
                if edge[rank] != 16+rank:
                    break
                suffix += 1
            groups[suffix][i//8] |= bit
        self.groups = [int.from_bytes(g,'little') for g in groups]
        self.ge = []
        self.le = []
        for coord in coords:
            masks = [int.from_bytes(block,'little') for block in coord]
            lo = [0]*(BOARD_SIZE+2)
            hi = [0]*(BOARD_SIZE+2)
            for value in range(1,BOARD_SIZE+1):
                lo[value] = lo[value-1] | masks[value]
            for value in range(BOARD_SIZE,0,-1):
                hi[value] = hi[value+1] | masks[value]
            self.le.append(lo)
            self.ge.append(hi)

    @lru_cache(maxsize=None)
    def cones(self, edge_id):
        upper = lower = self.all
        for rank,value in enumerate(self.edges[edge_id]):
            upper &= self.ge[rank][value]
            lower &= self.le[rank][value]
        return upper,lower

    def verify_stream(self, stream, label, expected):
        n,mode,bound,force = expected
        weights = [comb(n-BOARD_SIZE+b,b) for b in range(6)]

        def weight(bits):
            return sum(w*cardinality(bits & g) for w,g in zip(weights,self.groups) if g)

        header = tuple(map(int,stream.readline().split()))
        if header != expected:
            raise ValueError(f'Wrong problem header: {label}')
        witnesses=0

        def visit(allowed,required):
            nonlocal witnesses
            if weight(allowed) <= bound:
                return
            line = stream.readline()
            if not line:
                raise ValueError(f'Missing partition: {label}, {witnesses}')
            pieces = list(map(int,line.split()))
            union=0
            if len(pieces) != 4:
                raise ValueError('Wrong partition arity')
            for mask in pieces:
                if mask not in self.ids or mask & union or mask & ~BOARD:
                    raise ValueError('Invalid board partition')
                if not (allowed & (1 << self.ids[mask])):
                    raise ValueError('Unavailable board edge')
                union |= mask
            if union != BOARD:
                raise ValueError('Partition does not fill the board')
            witnesses += 1
            for mask in pieces:
                upper,lower = self.cones(self.ids[mask])
                if not (required & upper):
                    visit(allowed & ~upper,required)
                required |= lower

        visit(self.all,self.cones(self.ids[force])[1])
        if stream.read().strip():
            raise ValueError(f'Unconsumed witnesses: {label}')
        return witnesses

    def verify(self, path, expected):
        with path.open(encoding='ascii') as stream:
            return self.verify_stream(stream, path.name, expected)

def upper(n):
    if n == 22:
        return 13776
    return comb(n,5)-comb(n-3,5)-comb(n-8,4)+1

def cover_counts(n):
    return sum(comb(4, i) * comb(n - 4, 5 - i) for i in range(2, 5))


def vertex_mask(vertices):
    return sum(1 << (v - 1) for v in vertices)


def check_unit(path, expected):
    with Path(path).open(encoding="ascii") as stream:
        header = tuple(map(int, stream.readline().split()))
        if header != expected:
            raise ValueError(f"Wrong problem in {path}")
        n, k, quota, bound, *forced = header
        candidates = [
            edge for edge in combinations(range(1, n + 1), k)
            if any(v < quota * j for j, v in enumerate(edge, 1))
        ]
        ids = {vertex_mask(edge): i for i, edge in enumerate(candidates)}
        board_mask = (1 << (quota * k)) - 1
        parsed = 0

        # A cone is an intersection of cumulative masks, one per coordinate.
        # Required edges are only consulted on the partition ground set.
        width = (len(candidates) + 7) // 8
        positions = [[bytearray(width) for _ in range(n + 1)] for _ in range(k)]
        on_board = bytearray(width)
        for index, edge in enumerate(candidates):
            byte, bit = divmod(index, 8)
            flag = 1 << bit
            for coordinate, value in enumerate(edge):
                positions[coordinate][value][byte] |= flag
            if edge[-1] <= quota * k:
                on_board[byte] |= flag
        all_edges = (1 << len(candidates)) - 1
        board_edges = int.from_bytes(on_board, "little")
        lower_masks = []
        upper_masks = []
        for groups in positions:
            exact = [int.from_bytes(group, "little") for group in groups]
            lower = [0] * (n + 2)
            upper = [0] * (n + 2)
            for value in range(1, n + 1):
                lower[value] = lower[value - 1] | exact[value]
            for value in range(n, 0, -1):
                upper[value] = upper[value + 1] | exact[value]
            lower_masks.append(lower)
            upper_masks.append(upper)

        @lru_cache(maxsize=None)
        def cones(edge_id):
            higher = all_edges
            lower = board_edges
            for coordinate, value in enumerate(candidates[edge_id]):
                higher &= upper_masks[coordinate][value]
                lower &= lower_masks[coordinate][value]
            return higher, lower

        def visit(allowed, required):
            nonlocal parsed
            size = bin(allowed).count("1")
            if size <= bound:
                return
            line = stream.readline()
            if not line:
                raise ValueError(f"Missing partition after witness {parsed}")
            parsed += 1
            matching = list(map(int, line.split()))
            if len(matching) != quota:
                raise ValueError(f"Wrong matching size at witness {parsed}")
            union = 0
            for edge in matching:
                if edge not in ids or edge & union or edge & ~board_mask:
                    raise ValueError(f"Invalid partition at witness {parsed}")
                if not (allowed & (1 << ids[edge])):
                    raise ValueError(f"Unavailable member at witness {parsed}")
                union |= edge
            if union != board_mask:
                raise ValueError(f"Not a partition at witness {parsed}")
            for edge in matching:
                higher, lower = cones(ids[edge])
                if not (required & higher):
                    visit(allowed & ~higher, required)
                required |= lower

        required = 0
        for edge in forced:
            if edge not in ids or edge & ~board_mask:
                raise ValueError("Invalid forced edge")
            required |= cones(ids[edge])[1]
        visit(all_edges, required)
        if stream.read().strip():
            raise ValueError("Unused certificate records")
        return parsed




def main():
    verification = Path(__file__).resolve().parent
    data = verification.parent / "certificates"
    base_cases = (
        ("rank5_noncover.cert", 11628, (FORCE,)),
        ("rank5_noncover21_equality.cert", 11627, (FORCE, encode((1, 2, 3, 4, 20)))),
    )
    for name, bound, forced in base_cases:
        count = check_unit(data / "unit" / name, (21, 5, 4, bound, *forced))
        print(f"BASE_CASE_PASS {name} witnesses={count}", flush=True)

    boards = (Board(False), Board(True))
    weighted = data / "weighted"
    cap21 = 11627 - cover_counts(21)
    case21 = weighted / "021_1.cert"
    strict_count = boards[1].verify(case21, (21, 1, cap21, FORCE))
    print(f"FOUR_COVER_21_PASS bound={cap21 + cover_counts(21)} witnesses={strict_count}")
    totals = [0, 0]
    cells = 1
    for n in range(22, 140):
        for mode, board in enumerate(boards):
            bound = upper(n) - mode * cover_counts(n)
            path = weighted / f"{n:03}_{mode}.cert"
            totals[mode] += board.verify(path, (n, mode, bound, FORCE))
            cells += 1

    lines = case21.read_text(encoding="ascii").splitlines()
    pieces = lines[1].split()
    pieces[1] = pieces[0]
    lines[1] = " ".join(pieces)
    altered_stream = StringIO("\n".join(lines) + "\n")
    try:
        boards[1].verify_stream(altered_stream, "invalid.cert", (21, 1, cap21, FORCE))
    except ValueError as exc:
        if str(exc) != "Invalid board partition":
            raise
    else:
        raise ValueError("Duplicate partition member was accepted")

    print(f"EMC_STABILITY_PASS cells={cells} witnesses={sum(totals) + strict_count} "
          f"full={totals[0]} cover4={totals[1] + strict_count} negative_control=1")


if __name__ == "__main__":
    main()
