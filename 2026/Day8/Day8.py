import pathlib
from time import time


def parse(puzzle_input):
    values = puzzle_input.split("\n")
    seed = values[0].split(" ")[1]
    start = int(values[1].split(" ")[2])
    length = int(values[2].split(" ")[2])
    return seed, start, length


def part1(seed, start, length):
    result = 0
    print(seed, start, length)
    seed_points = {}
    for i in range(0, len(seed)):
        seed_points[seed[i]] = [i]
    i = 1
    total_length =  sum(map(len, seed_points.values()))
    while total_length < start + length:
        l = total_length
        for j in range((i - 1) * 2, i - 2, -1):
            for k, v in seed_points.items():
                if j in v:
                    v.append(l)
                    l += 1
        total_length = sum(map(len, seed_points.values()))
        i += 1
    to_print = ""
    for i in range(start - 1, start + length - 1):
        for k, v in seed_points.items():
            if i in v:
                to_print += k
                break
    return to_print


def part2(seed, start, length):
    result = ""
    for i in range(start - 1, start - 1 + length):
        result += (give_character(i, seed))
    return result

def give_character(index, seed):
    if index < len(seed):
        return seed[index]
    j = 0
    # this is the triangle number, which also reflects the growth of our seed
    while j*(j+1)//2 + len(seed) <= index:
        j = j + 1
    # final value of j is the step it was added
    # ((j -1) * j // 2 gives the value if j was one smaller, so what was previously there
    # basically how faraway it is
    offset = index - ((j - 1)*j // 2 + len(seed))
    # temp is the max of the indeces that were covered
    temp = j * 2 - 2 - offset
    return give_character(temp, seed)

def solve(puzzle_input):
    seed, start, length = parse(puzzle_input)
    sol1 = part1(seed, start, length)
    seed, start, length = parse(puzzle_input)
    sol2 = part2(seed, start + 100000000000000, length)
    return sol1, sol2

def run():
    start_time = time()
    puzzle_input = pathlib.Path("input").read_text().strip()
    solutions = solve(puzzle_input)
    print(solutions)
    print("This took ", time() - start_time)

run()
