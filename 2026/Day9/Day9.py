import pathlib
from time import time
from copy import deepcopy

def parse(puzzle_input):
    values = puzzle_input.split("\n")
    data = []
    for value in values:
        to_add = []
        for val in value:
            if val == ".":
                to_add.append(0)
            elif val == "#":
                to_add.append(1)
            elif val == "J":
                to_add.append(13)
            elif val == "|":
                to_add.append(2)
            elif val == "-":
                to_add.append(3)
            elif val == "F":
                to_add.append(5)
            elif val == "7":
                to_add.append(7)
            elif val == "L":
                to_add.append(11)
        data.append(to_add)
    return data


def calculate_printtimes(data):
    result = 0
    top_edge = 0
    for line in data:
        left_edge = 0
        for chara in line:
            if chara != 1 and chara != 0:
                result += chara * (1 + left_edge + top_edge)
            left_edge += 1000
        top_edge += 1
    return result


def what_could_fit(point, data):
    x, y = point[0], point[1]
    result = 0
    neighbours = [False, False, False, False]
    if len(data) > x + 1: # going down
        if data[x+1][y] == 0 or data[x+1][y] == 2 or data[x+1][y] == 11 or data[x+1][y] == 13:
            neighbours[0] = True
    if len(data[0]) > y + 1: # going right
        if data[x][y+1] == 0 or data[x][y+1] == 3 or data[x][y+1] == 7 or data[x][y+1] == 13:
            neighbours[1] = True
    if x - 1 >= 0: # going up
        if data[x-1][y] == 0 or data[x-1][y] == 2 or data[x-1][y] == 5 or data[x-1][y] == 7:
            neighbours[2] = True
    if y - 1 >= 0: #going left
        if data[x][y-1] == 0 or data[x][y-1] == 3 or data[x][y-1] == 11 or data[x][y-1] == 5:
            neighbours[3] = True
    if sum(neighbours) == 2:
        if neighbours[0] and neighbours[1]: #down and right
            return 5
        elif neighbours[0] and neighbours[2]: # down and up
            return 2
        elif neighbours[0] and neighbours[3]: #down and left
            return 7
        elif neighbours[1] and neighbours[2]: #right and up
            return 11
        elif neighbours[1] and neighbours[3]: # left and right
            return 3
        elif neighbours[2] and neighbours[3]: # up and left
            return 13
    elif sum(neighbours) > 2:
        if neighbours[1] and neighbours[3]:
            if data[x][y+1] == 3 or data[x][y+1] == 7 or data[x][y+1] == 13:
                if data[x][y-1] == 3 or data[x][y-1] == 11 or data[x][y-1] == 5:
                    return 3
        if neighbours[0] and neighbours[2]:
            if data[x+1][y] == 2 or data[x+1][y] == 11 or data[x+1][y] == 13:
                if data[x-1][y] == 2 or data[x-1][y] == 5 or data[x-1][y] == 7:
                    return 2
        if neighbours[0] and neighbours[1]:
            if data[x+1][y] == 2 or data[x+1][y] == 11 or data[x+1][y] == 13:
                if data[x][y+1] == 3 or data[x][y+1] == 7 or data[x][y+1] == 13:
                    return 5
        if neighbours[0] and neighbours[3]:
            if data[x+1][y] == 2 or data[x+1][y] == 11 or data[x+1][y] == 13:
                if data[x][y-1] == 3 or data[x][y-1] == 11 or data[x][y-1] == 5:
                    return 7
        if neighbours[1] and neighbours[2]:
            if data[x][y+1] == 3 or data[x][y+1] == 7 or data[x][y+1] == 13:
                if data[x-1][y] == 2 or data[x-1][y] == 5 or data[x-1][y] == 7:
                    return 11
        if neighbours[2] and neighbours[3]:
            if data[x - 1][y] == 2 or data[x - 1][y] == 5 or data[x - 1][y] == 7:
                if data[x][y-1] == 3 or data[x][y-1] == 11 or data[x][y-1] == 5:
                    return 13
    return data[x][y]


def part1(data):
    result = 0
    # good_printer(data)
    # print()
    changes = True
    while changes:
        changes = False
        for i in range(0, len(data)):
            for j in range(0, len(data[i])):
                if data[i][j] == 0:
                    if data[i][j] != what_could_fit((i, j), data):
                        data[i][j] = what_could_fit((i, j), data)
                        changes = True
        # good_printer(data)
        # print()
    return data


def good_printer(data):
    map = {0 : ".", 1 : "#", 2 : "|", 3: "-", 5: "F", 7: "7", 11: "L", 13: "J"}
    for line in data:
        printing = ""
        for chara in line:
            printing += map[chara]
        print(printing)


def check_loop(point, direction, data):
    # step from a loop with a direction to a .
    moves = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # down, right, up, left
    shape_directions = {2: (0, 2), 3: (1, 3), 5: (0, 1), 7: (0, 3), 11: (1, 2), 13: (2, 3)}
    x, y = point[0] + moves[direction][0], point[1] + moves[direction][1]
    came_from = (direction + 2) % 4
    length = 0
    while 0 <= x < len(data) and 0 <= y < len(data[0]) and data[x][y] in shape_directions:
        first, second = shape_directions[data[x][y]]
        if first == came_from: # leave through the side we didn't enter from
            leave = second
        else:
            leave = first
        x, y = x + moves[leave][0], y + moves[leave][1]
        came_from = (leave + 2) % 4
        length += 1
    return (x, y), length


def part2(data):
    result = 0
    # connecting groups:
    could_be = {}
    should_be = 0
    for line in data:
        for chara in line:
            if chara != 1:
                should_be += 1
    changes = True
    while changes:
        changes = False
        for i in range(0, len(data)):
            for j in range(0, len(data[i])):
                if data[i][j] == 0:
                    shape = what_must_fit((i, j), data, should_be)
                    if shape != 0:
                        data[i][j] = shape
                        changes = True
    return data


def get_neighbours(point, data):
    # the blocks from advanced_what_could_fit, just returned instead of used
    x, y = point[0], point[1]
    neighbours = [False, False, False, False]
    real_neighbours = [False, False, False, False]
    if len(data) > x + 1: # going down
        if data[x+1][y] == 0 or data[x+1][y] == 2 or data[x+1][y] == 11 or data[x+1][y] == 13:
            neighbours[0] = True
            if data[x+1][y] != 0:
                real_neighbours[0] = True
    if len(data[0]) > y + 1: # going right
        if data[x][y+1] == 0 or data[x][y+1] == 3 or data[x][y+1] == 7 or data[x][y+1] == 13:
            neighbours[1] = True
            if data[x][y+1] != 0:
                real_neighbours[1] = True
    if x - 1 >= 0: # going up
        if data[x-1][y] == 0 or data[x-1][y] == 2 or data[x-1][y] == 5 or data[x-1][y] == 7:
            neighbours[2] = True
            if data[x-1][y] != 0:
                real_neighbours[2] = True
    if y - 1 >= 0: # going left
        if data[x][y-1] == 0 or data[x][y-1] == 3 or data[x][y-1] == 11 or data[x][y-1] == 5:
            neighbours[3] = True
            if data[x][y-1] != 0:
                real_neighbours[3] = True
    return neighbours, real_neighbours

# there will always be a location (surely) where adding the wrong piece in will mean a small closed loop is created
def what_must_fit(point, data, should_be):
    x, y = point[0], point[1]
    neighbours, real_neighbours = get_neighbours(point, data)
    # avoid closing a loop that is too small
    moves = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # down, right, up, left
    shape_directions = {2: (0, 2), 3: (1, 3), 5: (0, 1), 7: (0, 3), 11: (1, 2), 13: (2, 3)}
    for d in range(4):
        if real_neighbours[d]: # connected to this side
            end, length = check_loop(point, d, data)
            if length + 2 < should_be: # the chain, plus start, plus end
                for i in range(0, 4):
                    if i != d and end == (x + moves[i][0], y + moves[i][1]):
                        neighbours[i] = False # connecting there would close the loop too early
    # which shapes are still possible?
    options = []
    for shape, directions in shape_directions.items():
        possible = True
        for d in range(0, 4):
            if d in directions and not neighbours[d]: # points somewhere it can't connect
                possible = False
            if d not in directions and real_neighbours[d]: # misses a connection that is certain
                possible = False
        if possible:
            options.append(shape)
    if len(options) == 1:
        return options[0]
    return 0


def solve(puzzle_input):
    data = parse(puzzle_input)
    sol1 = part1(data)
    data = parse(puzzle_input)
    sol2 = part2(data)
    return calculate_printtimes(sol1), calculate_printtimes(sol2)

def run():
    start_time = time()
    puzzle_input = pathlib.Path("input").read_text().strip()
    solutions = solve(puzzle_input)
    print(solutions)
    print("This took ", time() - start_time)

run()
