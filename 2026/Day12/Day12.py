import pathlib
from time import time


def parse(puzzle_input):
    values = puzzle_input.split("\n\n\n")
    maps = {}
    value_maps = {}
    for value in values:
        value = value.split("\n\n")
        temp = []
        for lines in value[1].split("\n"):
            temp.append(lines)
        maps[value[0][6]] = temp
        temp = []
        to_add = []
        for lines in value[2].split("\n"):
            for l in lines:
                if l == "#":
                   to_add.append(1)
                else:
                    to_add.append(0)
            temp.append(to_add)
            to_add = []
        value_maps[value[0][6]] = temp
    return maps, value_maps

def find_exits(size):
    middle = size // 2
    last = size - 1
    return {
        "north": (0, middle),
        "east": (middle, last),
        "south": (last, middle),
        "west": (middle, 0),
    }


# this is the links of the basic rooms, with no expansions
def find_links(grid, exits):
    links = {}
    look_around = [(-1, 0), (0, 1), (1, 0) ,(0, -1)]
    for direction, start in exits.items():
        distances = {start: 0}
        to_explore = [start]
        while len(to_explore):
            current = to_explore.pop(0)
            for dir in look_around:
                new = tuple(map(sum, zip(current, dir)))
                if new[0] >= 0 and new[0] < len(grid) and new[1] >= 0 and new[1] < len(grid[0]) and grid[new[0]][new[1]] == 0 and new not in distances:
                    distances[new] = distances[current] + 1
                    to_explore.append(new)
        for to_direction, end in exits.items():
            if to_direction != direction and end in distances:
                links[(direction, to_direction)] = distances[end]
    return links


def find_macro_links(grid, links):
    exits = find_exits(len(grid))
    macro_links = {}
    for direction, start in exits.items():
        best_score = shortest_path(grid, links, [(start[0], start[1], direction)])
        for to_direction, end in exits.items():
            if direction != to_direction and (end[0], end[1], to_direction) in best_score:
                macro_links[(direction, to_direction)] = best_score[(end[0], end[1], to_direction)]
    return macro_links


def shortest_path(grid, links, starts):
    look_around = {"north": (-1, 0), "east": (0, 1), "south": (1, 0), "west": (0, -1)}
    opposite = {"north": "south", "south": "north", "east": "west", "west": "east"}
    best_score = {}
    for start in starts:
        best_score[start] = 0
    changes = True
    while changes:
        changes = False
        for (x, y, side), score in list(best_score.items()):
            options = []
            room = grid[x][y]
            # we walk through the room
            for (direction, to_direction), distance in links[room].items():
                if direction == side:
                    options.append(((x, y, to_direction), score + distance))

            # we go to another room
            dir_step = look_around[side]
            new = tuple(map(sum, zip((x, y), dir_step)))
            if 0 <= new[0] < len(grid) and 0 <= new[1] < len(grid):
                options.append(((new[0], new[1], opposite[side]), score + 1))

            for new_pos, new_score in options:
                if new_pos not in best_score or new_score < best_score[new_pos]:
                    best_score[new_pos] = new_score
                    changes = True
    return best_score

def part1(maps, value_maps):
    result = 0
    # find entrance and exit for each value_maps
    a = value_maps["T"]
    exits = find_exits(len(a))
    links = {}
    for name, grid in value_maps.items():
        links[name] = find_links(grid, exits)

    print(links)
    # expand 8 times
    for i in range(0, 8):
        new_links = {}
        for name, grid in maps.items():
            new_links[name] = find_macro_links(grid, links)
        links = new_links
        print(new_links)

    workshop = maps["T"]
    starts = [(x, 0, "west") for x in range(len(workshop))]
    best_score = shortest_path(workshop, links, starts)
    shortest = None
    for x in range(len(workshop)):
        exit = (x, len(workshop) - 1, "east")
        if exit in best_score:
            if shortest != None and best_score[exit] < shortest:
                shortest = best_score[exit]
            elif shortest == None:
                shortest = best_score[exit]
    return shortest


def solve(puzzle_input):
    maps, value_maps = parse(puzzle_input)
    sol1 = part1(maps, value_maps)
    return sol1


def run():
    start_time = time()
    puzzle_input = pathlib.Path("input").read_text().strip()
    solutions = solve(puzzle_input)
    print(solutions)
    print("This took ", time() - start_time)

run()
