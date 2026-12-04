import pathlib
from time import time
import itertools

def parse(puzzle_input):
    values = puzzle_input.split("\n")
    result = []
    for line in values:
        data = []
        for value in line:
            if value == "r":
                data.append(1)
            elif value == "o":
                data.append(2)
            elif value == "y":
                data.append(3)
            elif value == "g":
                data.append(4)
            elif value == "b":
                data.append(5)
            elif value == "v":
                data.append(6)
            else:
                data.append(0)
        result.append(data)
    return result


def part1(data):
    result = 0
    for barcode in data:
        result += check_sequence(barcode)
    return result


def check_sequence(barcode):
    for i in range(1, len(barcode)):
        start = barcode[:i]
        end = barcode[i:]
        good = True
        for j in range(0, len(end)):
            if start[j % i] == 0 and end[j] != 0:
                start[j % i] = end[j]
            elif start[j % i] != 0 and end[j] != 0 and start[j % i] != end[j]:
                good = False
                break
        if good:
            return i
    return len(barcode)


def part2(data):
    new_data = list(itertools.chain.from_iterable(data))
    return check_sequence(new_data)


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
