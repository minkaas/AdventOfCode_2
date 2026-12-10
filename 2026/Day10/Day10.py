import pathlib
from time import time
import math
import heapq

def parse(puzzle_input):
    values = puzzle_input.split("\n\n")
    data = []
    for grid in values:
        grid_lines = grid.split("\n")
        grid_temp = []
        for line in grid_lines:
            to_add = []
            for chara in line:
                if chara == "@": # robot, we give them 3
                    to_add.append(3)
                elif chara == "S": # start, we give them 2
                    to_add.append(2)
                elif chara == ".": # path, we give it 1
                    to_add.append(1)
                elif chara == "#":
                    to_add.append(0)
            grid_temp.append(to_add)
        data.append(grid_temp)
    return data


def print_grid(data):
    for i in range(0, len(data)):
        to_print = ""
        for j in range(0, len(data[i])):
            if data[i][j] == 0:
                to_print += '#'
            elif data[i][j] == 1:
                to_print += '.'
            elif data[i][j] == 2:
                to_print += 'S'
            elif data[i][j] == 3:
                to_print += '@'
        print(to_print)


def find_start_end(data):
    start, end = [], []
    for i in range(0, len(data)):
        for j in range(0, len(data[i])):
            if data[i][j] == 3:
                start.append((i, j))
            elif data[i][j] == 2:
                end.append((i, j))
    return start, end


def get_neighbours(current, data):
    neighbours = []
    look_around = [(-1, 0), (0, 1), (1, 0), (0, -1)] # 0 north 1 east 2 south 3 west
    for look in look_around:
        new = tuple(map(sum, zip(current, look)))
        if data[new[0]][new[1]] != 0:
            neighbours.append(new)
    return neighbours


def do_search(data, start, goal):
    look_around = [(-1, 0), (0, 1), (1, 0), (0, -1)] # 0 north 1 east 2 south 3 west
    to_explore = [start]
    cameFrom = {}
    best_score = {}
    best_score[start] = 0
    best_score[(-1, -1)] = math.inf
    direction = {}
    direction[start] = 1
    while len(to_explore):
        current = (-1, -1)
        for i in range(0, len(to_explore)):
            if best_score[to_explore[i]] < best_score[current]:
                current = to_explore[i]
        to_explore.remove(current)
        if current == goal:
            dir = look_around.index((cameFrom[current][0] - current[0], cameFrom[current][1] - current[1]))
            return reconstruct_path(cameFrom, current, dir)
        neighbours = get_neighbours(current, data)
        for bour in neighbours:
            dir = look_around.index((bour[0] - current[0], bour[1] - current[1]))
            if direction[current] != dir:
                tent_score = best_score[current] + 1001
            else:
                tent_score = best_score[current] + 1
            direction[bour] = dir
            if bour not in best_score:
                cameFrom[bour] = current
                best_score[bour] = tent_score
                to_explore.append(bour)
            elif best_score[bour] >= tent_score:
                cameFrom[bour] = current
                best_score[bour] = tent_score
                if bour not in to_explore:
                    to_explore.append(bour)


def get_direction(one, two):
    look_around = [(-1, 0), (0, 1), (1, 0), (0, -1)] # 0 north 1 east 2 south 3 west
    return look_around.index((two[0]-one[0], two[1]-one[1]))


def reconstruct_path(cameFrom, current, current_direction):
    result_path = []
    result = 0
    look_around = [(-1, 0), (0, 1), (1, 0), (0, -1)] # 0 north 1 east 2 south 3 west
    while current in cameFrom.keys():
        result_path.insert(0, current)
        new = cameFrom[current]
        if look_around.index((current[0] - new[0], current[1] - new[1])) != current_direction:
            result += 1001
            current_direction = look_around.index((current[0] - new[0], current[1] - new[1]))
        else:
            result += 1
        current = new
    return result, result_path



def part1(data):
    result = []
    # WE BE STEALING PATHFINDING FROM DAY 16 2024
    for grid in data:
        start, end = find_start_end(grid)
        values = 0
        j = 0
        for i in range(0, len(start)):
            st = start[i]
            en = end[i]
            temp_grid = [x[j:en[1]+2] for x in grid]
            new_start, new_end = find_start_end(temp_grid)
            path_length, result_path = do_search(temp_grid, new_start[0], new_end[0])
            values += (len(result_path))
            j = en[1] + 1
        result.append(values)
    return math.prod(result)


def get_neighbour(grid, start, direction):
    new = tuple(map(sum, zip(start, direction)))
    if grid[new[0]][new[1]] != 0:
        return new
    return start


def get_distance(grid, end):
    look_around = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    distances = {}
    queue = []
    for en in end:
        distances[en] = 0
        queue.append(en)
    while queue:
        current = queue.pop(0)
        for dir in look_around:
            new = get_neighbour(grid, current, dir)
            if new not in distances:
                distances[new] = distances[current] + 1
                queue.append(new)
    return distances


def heuristic(state, distances):
    worst = 0
    for start in state:
        worst = max(worst, distances[start])
    return worst


def part2(data):
    look_around = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    all_grids = len(data)
    curremt = 1
    total = 1
    for grid in data:
        start, end = find_start_end(grid)
        start, end = tuple(sorted(start)), frozenset(end)
        distances = get_distance(grid, end)
        best_score = {start: 0}
        current_guess = heuristic(start, distances)
        to_explore = {current_guess: [(0, start)]}
        answer = None
        while answer is None:
            if current_guess not in to_explore or len(to_explore[current_guess]) == 0:
                current_guess += 1
                continue
            dist, state = to_explore[current_guess].pop()
            if dist == best_score[state]:
                if len(set(state)) == len(state) and frozenset(state) == end:
                    answer = dist
                    break
                for dir in look_around:
                    move_one = []
                    for robot in state:
                        move_one.append(get_neighbour(grid, robot, dir))
                    move_one = tuple(sorted(move_one))
                    if move_one not in best_score or dist + 1 < best_score[move_one]:
                        best_score[move_one] = dist + 1
                        guess = dist + 1 + heuristic(move_one, distances)
                        if guess not in to_explore:
                            to_explore[guess] = []
                        to_explore[guess].append((dist + 1, move_one))
        print(f"Done with grid {curremt} out of {all_grids}")
        curremt += 1
        total *= answer
    return total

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
