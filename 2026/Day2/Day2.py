import pathlib
from time import time


def parse(puzzle_input):
    values = puzzle_input.split("\n")[0]
    data = []
    for value in values:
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
    return data


def part1(data):
    result = 0
    data.insert(0, 1)
    for i in range(1, len(data)):
        cur = data[i]
        prev = data[i-1]
        if cur > prev:
            result += cur - prev
        elif cur == prev:
            result += 6
        else:
            result += 6 - (prev - cur)
    return result


def part2(data, real_input=True):
    # path the looooong
    result = 0
    first2 = True
    first3 = True
    first4 = True
    first5 = True
    first6 = True
    for point in data:
        if point == 1:
            result += 6
        elif point == 6 and first6:
            first6 = False
            result += 5
        elif point == 6:
            result += 6
        elif point == 5 and first5:
            first5 = False
            result += 5
        elif point == 5:
            result += 6
        elif point == 4 and first4:
            first4 = False
            result += 5
        elif point == 4:
            result += 6
        elif point == 3 and first3:
            first3 = False
            result += 5
        elif point == 3:
            result += 6
        elif point == 2 and first2 and real_input:
            first2 = False
            result += 4
        elif point == 2 and first2:
            first2 = False
            result += 5
        elif point == 2:
            result += 6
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
