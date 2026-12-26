"""Recompute every main bound from the game rules. Requires only Python 3.8+."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import permutations, product
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / 'data'

def unique(pairs):
    mapping = {}
    for key, value in pairs:
        if key in mapping:
            raise ValueError(f'duplicate key {key}')
        mapping[key] = value
    return mapping

def load(name):
    return json.loads((DATA / f'{name}.json').read_text(), object_pairs_hook=unique)

def feedback(q, secret):
    unmatched_q = []
    unmatched_s = []
    for a, b in zip(q, secret):
        if a != b:
            unmatched_q.append(a)
            unmatched_s.append(b)
    black = len(q) - len(unmatched_q)
    white = 0
    for a in unmatched_q:
        if a in unmatched_s:
            unmatched_s.remove(a)
            white += 1
    return (len(q) + 1) * black + white

def play_one(words, first, table):
    n = len(words)
    depths = []
    visited = set()
    for secret in words:
        q = first
        trail = set()
        while words[q] != secret:
            if q in trail:
                raise ValueError(f'nonterminating play for {secret}')
            trail.add(q)
            key = f'{q}|{feedback(words[q], secret)}'
            visited.add(key)
            q = table[key]
            assert type(q) is int and 0 <= q < n
        depths.append(len(trail) + 1)
    assert visited == set(table)
    return depths

def group_costs(words, depths):
    return tuple(sum(depth for w, depth in zip(words, depths) if w[0] == c) for c in range(3))

class Oracle:
    """Bellman recurrence over posterior subsets; only correct guesses terminate."""
    def __init__(self, pegs=4, colours=3):
        self.words = list(product(range(colours), repeat=pegs))
        self.all = (1 << len(self.words)) - 1
        self.masks = []
        for q in self.words:
            masks = defaultdict(int)
            for i, secret in enumerate(self.words):
                if q != secret:
                    masks[feedback(q, secret)] |= 1 << i
            self.masks.append(dict(masks))

    def children(self, state, q):
        return [(answer, state & mask) for answer, mask in self.masks[q].items() if state & mask]

    def recurrence(self, weights):
        @lru_cache(None)
        def weight(state):
            if not state:
                return 0
            bit = state & -state
            return weights[bit.bit_length() - 1] + weight(state ^ bit)

        def price(state, q):
            children = self.children(state, q)
            if any(child == state for answer, child in children):
                return None
            return weight(state) + sum(best(child) for answer, child in children)

        @lru_cache(None)
        def best(state):
            if state & (state - 1) == 0:
                return weight(state)
            return min(v for q in range(len(self.words)) for v in [price(state, q)] if v is not None)

        @lru_cache(None)
        def choices(state):
            value = best(state)
            return tuple(q for q in range(len(self.words)) if price(state, q) == value)
        return best, choices

def full_replay(board):
    tree = load('full')
    phases = {}
    plain = defaultdict(set)
    depths = []
    used = set()
    for i, secret in enumerate(board.words):
        state = board.all
        turn = 1
        while True:
            used.add(str(state))
            q = tree[str(state)]
            if board.words[q] == secret:
                break
            answer = feedback(board.words[q], secret)
            state = dict(board.children(state, q))[answer]
            next_q = tree[str(state)]
            key = (q, answer, turn % 2)
            assert phases.setdefault(key, next_q) == next_q
            plain[q, answer].add(next_q)
            turn += 1
            assert turn <= len(board.words)
        depths.append(turn)
    assert set(tree) == used
    # Now run the agent with only the previous question, reply and one toggled bit.
    for secret, expected in zip(board.words,depths):
        q = tree[str(board.all)]
        phase = 1
        for turn in range(1, expected + 1):
            if board.words[q] == secret:
                break
            q = phases[q, feedback(board.words[q], secret), phase]
            phase ^= 1
        assert turn == expected and board.words[q] == secret
    assert sum(len(v)>1 for v in plain.values()) == 1
    return group_costs(board.words,depths)

def check_forced_collision(board, choices):
    words = board.words
    def index(text):
        return words.index(tuple(map(int,text)))
    def require_path(sequence):
        state = board.all
        for guess, reply in sequence:
            q = index(guess)
            assert choices(state) == (q,) or state == board.all and q in choices(state)
            state = dict(board.children(state, q))[reply[0]*5+reply[1]]
        return choices(state)
    opening = words[index('1012')]
    equivalent = {words.index(tuple(colours[opening[i]] for i in (0,*perm)))
                  for colours in ((0,1,2),(0,2,1)) for perm in permutations((1,2,3))}
    assert len(equivalent) == 12 and set(choices(board.all)) == equivalent
    a = require_path([('1012',(3,0)),('2211',(1,1))])
    b = require_path([('1012',(1,2)),('1220',(1,2)),('2211',(1,1))])
    assert a == (index('1010'),) and b == (index('0021'),)
    print('12 optimal openings in one orbit; (2211,1 black,1 white) forces 1010 and 0021')

def main():
    if not __debug__:
        raise RuntimeError('Run without -O: this checker uses assertions.')
    words = list(product(range(6), repeat=4))
    for name, histogram in [('5626',[1,8,89,648,550]),('5625',[1,8,89,650,547,1])]:
        d = load(f'standard-{name}')
        depths = play_one(words, words.index(tuple(map(int,d['first']))), d['table'])
        assert list(sorted(Counter(depths).items())) == list(enumerate(histogram, 1))
        assert sum(depths) == int(name)
        print('4 by 6', name, histogram)
    board = Oracle()
    uniform, _ = board.recurrence([1]*81)
    low = (1<<27) - 1
    assert (uniform(board.all), uniform(low), uniform(board.all ^ low)) == (246,71,153)
    heavy, _ = board.recurrence([2]*27+[1]*54)
    assert heavy(board.all) == 318
    light, choices = board.recurrence([1]*27+[2]*54)
    assert light(board.all) == 399
    check_forced_collision(board, choices)
    print('subset lower bounds U=246, L=71, V=153; two weighted full costs 318 and 399')
    for name, expected in [('light-early',(246,154)),('light-delay',(247,153)),
                            ('heavy-early',(246,72)),('heavy-late',(247,71))]:
        d = load(name)
        costs = group_costs(board.words, play_one(board.words,d['first'],d['table']))
        assert (sum(costs),sum(costs[1:]) if name.startswith('light') else costs[0]) == expected
        print(name, costs, expected)
    costs = full_replay(board)
    assert (sum(costs),sum(costs[1:])) == (246,153)
    print('full policy and one-bit parity replay:', costs)
    print('PASS')
if __name__=='__main__':
    main()
