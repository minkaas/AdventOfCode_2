import pathlib
from time import time


def parse(puzzle_input):
    values = puzzle_input.split("\n")
    data = {}
    for value in values:
        vals = value.split("-")
        temp = []
        for val in vals[1].split(","):
            temp.append(int(val))
        data[int(vals[0])] = temp
    to_add = []
    first = True
    while len(to_add) or first:
        first = False
        to_add = []
        for point in data:
            for link in data[point]:
                if link in data:
                    if point not in data[link]:
                        data[link].append(point)
                else:
                    to_add.append((link, point))
        for entry in to_add:
            data[entry[0]] = [entry[1]]
    return data


def part1(data):
    result = 0
    corners = []
    sides = []
    middles = []
    for point in data:
        if len(data[point]) == 2:
            corners.append(point)
        if len(data[point]) == 3:
            sides.append(point)
        else:
            middles.append(point)
    # figure out width and height
    for corner in corners:
        visited = [corner]
        start = data[corner][0]
        i = 2
        while start not in corners:
            i += 1
            visited.append(start)
            for point in data[start]:
                if point in corners and point not in visited:
                    start = point
                    break
                if point in sides and point not in visited:
                    start = point
    # it's a perfect square, w/h = 41 so we need to find the 21st (20 at one side, 20 at the other)
    middle = i // 2 + 1
    visited = [corners[0]]
    i = 1
    start = corners[0]
    must_have = data[start]
    must_not = []
    while i != middle:
        # it needs to have these values:
        for point in data:
            if must_have[0] in data[point] and must_have[1] in data[point]:
                if len(must_not) and must_not[0] not in data[point] and must_not[1] not in data[point]:
                    visited.append(point)
                    must_not = must_have[:]
                    must_have = data[point]
                    must_have.remove(must_not[0])
                    must_have.remove(must_not[1])
                    i += 1
                elif len(must_not) == 0 and point not in visited:
                    visited.append(point)
                    must_not = must_have[:]
                    must_have = data[point]
                    must_have.remove(must_not[0])
                    must_have.remove(must_not[1])
                    i += 1
    return visited[-1]


def part2(data, input=True):
    result = 0
    corners = []
    sides = []
    middles = []
    for point in data:
        if len(data[point]) == 2:
            corners.append(point)
        if len(data[point]) == 3:
            sides.append(point)
        else:
            middles.append(point)
    grid = draw_graph(data, corners, sides, 41)
    for i in range(0, len(grid)):
        for j in range(0, len(grid[0])):
            if grid[i][j] == 2026:
                return (i+20, j+26) # sorry for hardcoding
    return result


def draw_graph(data, corners, sides, length):
    # align the data:
    grid = []
    corner = corners[0]
    visited = [corner]
    visited_line = [corner]
    start = data[corner][0]
    while start not in corners:
        visited.append(start)
        visited_line.append(start)
        for point in data[start]:
            if point in corners and point not in visited:
                start = point
                visited.append(start)
                visited_line.append(start)
                break
            if point in sides and point not in visited:
                start = point
    grid.append(visited_line)
    visited_line = [data[corner][1]]
    visited.append(data[corner][1])
    next_start = data[corner][1]
    for point in data[next_start]:
        if len(data[point]) == 4 and visited[1] in data[point]:
            next_start = point
    i = 2
    while next_start not in sides:
        visited_line.append(next_start)
        visited.append(next_start)
        for point in data[next_start]:
            if point in sides and point not in visited:
                if visited[i] in data[point]:
                    next_start = point
                    visited_line.append(point)
                    visited.append(point)
                    i += 1
            elif visited[i] in data[point] and next_start in data[point] and point not in visited:
                next_start = point
                i += 1
    grid.append(visited_line)
    next_start = visited[i]
    for point in data[next_start]:
        if point not in visited:
            start = point
    i += 2
    while start not in corners:
        visited_line = [start]
        visited.append(start)
        for point in data[start]:
            if point not in sides and point not in corners and point not in visited:
                next_start = point
        while next_start not in sides:
            visited_line.append(next_start)
            visited.append(next_start)
            for point in data[next_start]:
                above_this = visited[i]
                surrounding = data[point]
                if point in sides and point not in visited and visited[i] in data[point]:
                    next_start = point
                    visited_line.append(next_start)
                    visited.append(next_start)
                    i += 1
                if visited[i] in data[point] and point not in visited:
                    next_start = point
                    i += 1
        grid.append(visited_line)
        next_start = visited[i]
        for point in data[next_start]:
            if point not in visited:
                start = point
        i = len(visited) - length + 2
    # last line
    visited_line = [start]
    visited.append(start)
    for point in data[start]:
        if point not in visited:
            next_start = point
    while next_start not in corners:
        visited.append(next_start)
        visited_line.append(next_start)
        for point in data[next_start]:
            if point in corners and point not in visited:
                next_start = point
                visited.append(next_start)
                visited_line.append(next_start)
                break
            if point in sides and point not in visited:
                next_start = point
    grid.append(visited_line)
    return grid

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
