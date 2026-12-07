import pathlib
from time import time
import z3

def parse(puzzle_input):
    values = puzzle_input.split("\n")
    data = []
    is_at = {}
    is_from = {}
    is_between = []
    all_values = len(values)
    for value in values:
        words = value.split()
        if "at" in words:
            coords = words[3].split(",")
            is_at[words[0]] = (int(coords[0]), int(coords[1]))
        elif "from" in words:
            coords = words[2].split(",")
            is_from[(words[0], words[4])] = (eval(coords[0]), eval(coords[1]))
        elif "between" in words:
            is_between.append([words[3], words[5], words[0]])
    return is_at, is_between, is_from, all_values


def part1(is_at, is_between, is_from):
    # # get all coordinates:
    print(is_at)
    print(is_from)
    print(is_between)
    while "SHOVEL" not in is_at:
        to_remove_from = []
        for k in is_from:
            if k[1] in is_at:
                prev_coords = is_at[k[1]]
                v = is_from[k]
                new_coords = (prev_coords[0] + v[0], prev_coords[1] + v[1])
                is_at[k[0]] = new_coords
                to_remove_from.append(k)
        for entry in to_remove_from:
            del is_from[entry]
        to_remove_between = []
        for k in is_between:
            if k[0] in is_at and k[1] in is_at:
                one = is_at[k[0]]
                two = is_at[k[1]]
                is_at[k[2]] = ((one[0] + two[0]) // 2, (one[1] + two[1]) // 2)
                to_remove_between.append(k)
        for entry in to_remove_between:
            is_between.remove(entry)
    print(is_at)
    return is_at["SHOVEL"]


def part2(is_at, is_between, is_from):
    s = z3.Solver()
    P = lambda name: z3.Reals(f"{name}_x {name}_y")

    for name, (x, y) in is_at.items():
        px, py = P(name)
        s.add(px == x, py == y)

    # means  a = b + v
    for (a, b), v in is_from.items():
        for p, q, d in zip(P(a), P(b), v):
            s.add(p == q + d)

    # m is between b and c  ->  2m = b + c
    for b, c, m in is_between:
        for pm, pb, pc in zip(P(m), P(b), P(c)):
            s.add(2 * pm == pb + pc)

    assert s.check() == z3.sat
    model = s.model()

    out = []
    for v in P("X"):
        f = model.eval(v, model_completion=True).as_fraction()
        out.append(int(f) if f.denominator == 1 else f)
    return tuple(out)


def solve(puzzle_input):
    is_at, is_between, is_from, all_values = parse(puzzle_input)
    sol1 = part1(is_at, is_between, is_from)
    is_at, is_between, is_from, all_values = parse(puzzle_input)
    sol2 = part2(is_at, is_between, is_from)
    return sol1, sol2

def run():
    start_time = time()
    puzzle_input = pathlib.Path("input").read_text().strip()
    solutions = solve(puzzle_input)
    print(solutions)
    print("This took ", time() - start_time)

run()
