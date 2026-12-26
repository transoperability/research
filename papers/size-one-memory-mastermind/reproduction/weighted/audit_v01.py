"""Enumerate the posterior DAG and evaluate each action with exact weights."""

from collections import defaultdict
from itertools import permutations, product


def score(question, secret, colours):
    black = sum(asked == actual for asked, actual in zip(question, secret))
    matches = sum(min(question.count(colour), secret.count(colour))
                  for colour in colours)
    return black, matches - black


class PosteriorGraph:
    def __init__(self, pegs, colours):
        self.words = tuple("".join(word) for word in product(colours, repeat=pegs))
        self.full = frozenset(self.words)
        self.win = (pegs, 0)
        self.replies = {
            question: {secret: score(question, secret, colours) for secret in self.words}
            for question in self.words
        }

    def partition(self, state, question):
        classes = defaultdict(set)
        for secret in state:
            classes[self.replies[question][secret]].add(secret)
        return {reply: frozenset(secrets) for reply, secrets in classes.items()
                if reply != self.win}

    def evaluate(self, starting_states, weight_vectors):
        # Discover the graph without using costs or eliminating tied questions.
        layers = [set() for _ in range(len(self.words) + 1)]
        for state in starting_states:
            layers[len(state)].add(state)
        action_count = 0
        for layer in reversed(layers):
            for state in layer:
                for question in self.words:
                    action_count += 1
                    for child in self.partition(state, question).values():
                        if child != state:
                            layers[len(child)].add(child)
        values = {}
        self.actions = {}
        for layer in layers:
            for state in layer:
                base = tuple(sum(weights[secret] for secret in state)
                             for weights in weight_vectors)
                action_values = {}
                for question in self.words:
                    children = self.partition(state, question).values()
                    if state not in children:
                        action_values[question] = tuple(
                            weight + sum(values[child][i] for child in children)
                            for i, weight in enumerate(base)
                        )
                self.actions[state] = action_values
                values[state] = tuple(map(min, zip(*action_values.values())))
        print(f"graph states={len(values)} actions examined per pass={action_count} "
              f"progressing actions={sum(map(len, self.actions.values()))}")
        return values

    def ranked(self, state, vector):
        return sorted((costs[vector], question)
                      for question, costs in self.actions[state].items())

    def show(self, state, vector, caption, expected=None):
        ranked = self.ranked(state, vector)
        best = ranked[0][0]
        optima = tuple(question for cost, question in ranked if cost == best)
        runner_up = next((cost for cost, _ in ranked if cost > best), None)
        print(f"{caption} |S|={len(state)} best={best} next_distinct={runner_up} "
              f"optima={','.join(optima)}")
        if expected is not None:
            assert optima == expected, (caption, optima, expected)
        return best, optima

    def follow(self, vector, history, expected):
        state = self.full
        for step, (question, reply) in enumerate(history, 1):
            if step > 1:
                self.show(state, vector, f"turn {step}", (question,))
            state = self.partition(state, question)[reply]
        self.show(state, vector, f"turn {len(history) + 1}", (expected,))
        print(f"terminal posterior {','.join(sorted(state))}")


def first_peg_tests():
    priors = ((1, 1, 1), (1, 2, 2), (3, 4, 4), (1, 3, 3), (2, 1, 1))
    for pegs in (2, 3, 4):
        print(f"\nfirst peg priors, board {pegs}x3")
        board = PosteriorGraph(pegs, "012")
        light = frozenset(word for word in board.words if word[0] == "0")
        heavy = board.full - light
        weight_vectors = [{word: weights[int(word[0])] for word in board.words}
                          for weights in priors]
        values = board.evaluate((board.full, light, heavy), weight_vectors)
        for vector, prior in enumerate(priors):
            best, optima = board.show(board.full, vector, str(prior))
            ranked = board.ranked(board.full, vector)
            by_colour = [min(cost for cost, question in ranked if question[0] == colour)
                         for colour in "012"]
            print(f"root minima by leading colour 0,1,2: {by_colour}")
            if pegs == 4 and 1 <= vector <= 3:
                orbit = tuple(sorted({colour + "".join(tail) for colour in "12"
                                      for tail in permutations("012")}))
                assert best == 246 * prior[0] + 153 * (prior[1] - prior[0])
                assert optima == orbit
                board.follow(vector, (("1012", (3, 0)), ("2211", (1, 1))), "1010")
                board.follow(vector, (("1012", (1, 2)), ("1220", (1, 2)),
                                      ("2211", (1, 1))), "0021")
        if pegs == 4:
            assert (values[board.full][0], values[light][0], values[heavy][0]) == (246, 71, 153)
            assert values[board.full][4] == 318
            print("uniform total, low and high subsets: 246 71 153")


def verify_equal_turn_collision():
    print("\nproduct prior, board 3x4")
    board = PosteriorGraph(3, "0123")
    weights = {word: (1, 1, 2, 2)[int(word[0])] *
               (2, 1, 1, 2)[int(word[1])] *
               (1, 2, 2, 1)[int(word[2])] for word in board.words}
    assert sum(weights.values()) == 216
    board.evaluate((board.full,), (weights,))
    best, _ = board.show(board.full, 0, "opening", ("220", "313"))
    assert best == 646
    for first, reply, second, third in (
        ("220", (0, 2), "302", "012"),
        ("220", (2, 0), "302", "200"),
        ("313", (2, 0), "231", "311"),
        ("313", (0, 2), "231", "130"),
    ):
        print(f"{first} {reply} -> {second} (1, 1)")
        board.follow(0, ((first, reply), (second, (1, 1))), third)


if __name__ == "__main__":
    first_peg_tests()
    verify_equal_turn_collision()
    print("\nPASS")
