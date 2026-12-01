import pathlib
from time import time


def parse(puzzle_input):
    values = puzzle_input.split("\n")
    data = []
    for value in values:
        data.append(int(value))
    return data


def part1(data):
    counter = {}
    for value in data:
        if value in counter:
            counter[value] += 1
        else:
            counter[value] = 1
    sorted_dict = {k: v for k, v in sorted(counter.items(), key=lambda item: item[1], reverse=True)}
    values = list(sorted_dict.keys())[:-3]
    result = values[0] * values[1] * values[2]
    return result


def part2(data):
    counter = {}
    for value in data:
        if value in counter:
            counter[value] += 1
        else:
            counter[value] = 1
    sorted_dict = {k: v for k, v in sorted(counter.items(), key=lambda item: item[1])}
    values = list(sorted_dict.keys())[:-3]
    result = values[0] * values[1] * values[2]
    return result


def solve(puzzle_input):
    data = parse(puzzle_input)
    sol1 = part1(data)
    data = parse(puzzle_input)
    sol2 = part2(data)
    return sol1, sol2


def run():
    start_time = time()
    puzzle_input = pathlib.Path("input").read_text().strip()
    solutions = solve(puzzle_input)
    print(solutions)
    print("This took ", time() - start_time)

run()
