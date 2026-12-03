import pathlib
from time import time
import copy


def parse(puzzle_input):
    values = puzzle_input.split("\n")
    data = []
    for value in values:
        temp = []
        for val in value:
            if val == '.':
                temp.append(0)
            else:
                temp.append(1)
        data.append(temp)
    data.append([0] * len(data[0]))
    data.insert(0, [0] * len(data[0]))
    for row in data:
        row.append(0)
        row.insert(0, 0)
    return data


def part1(data):
    result = 0
    for i in range(1, len(data)-1):
        for j in range(1, len(data[i]) - 1):
            if data[i][j] == 1:
                result += check_square(data, (i, j))
    return result


def check_square(data, coords):
    x, y = coords[0], coords[1]
    result = 0
    for j in range(y + 1, len(data[x]) - 1):
        if data[x][j] == 1:
            diff = j - y
            if x + diff < len(data) and data[x + diff][y] == 1 and data[x + diff][j] == 1:
                result += 1
    return result


def part2(data):
    result = 0
    for i in range(1, len(data)-1):
        for j in range(1, len(data[i]) - 1):
            if data[i][j] == 1:
                result += check_manhattan_square(data, (i, j))
    return result


def check_manhattan_square(data, coords):
    x, y = coords[0], coords[1]
    result = 0
    for i in range(x + 1, len(data) - 1):
        for j in range(0, len(data[x]) - 1):
            if data[i][j] == 1 and (i, j):
                diff_y = abs(j - y)
                diff_x = abs(i - x)
                if x + diff_y < len(data) and y + diff_x < len(data[0]) and i + diff_y < len(data) and j + diff_x < len(data[0]):
                    if data[x + diff_y][y + diff_x] == 1 and data[i + diff_y][j + diff_x] == 1:
                        if difference((x, y), (i + diff_y, j + diff_x)) == difference((i, j), (x + diff_y, y + diff_x)):
                            result += 1
                            # print((x, y), (i, j), (x + diff_y, y + diff_x), (i + diff_y, j + diff_x))
    return result


def difference(coord1, coord2):
    return abs(coord1[0] - coord2[0]) + abs(coord1[1] - coord2[1])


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
