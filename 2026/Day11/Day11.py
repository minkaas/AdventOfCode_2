import pathlib
from time import time


def parse(puzzle_input):
    values = puzzle_input.split("\n")
    data = []
    for value in values:
        data.append(value)
    return data


def do_minus(instruction, value):
    charas = instruction.split(" ")
    if ">" in instruction:
        if charas[6] == "acc":
            if value > int(charas[8]):
                return int(charas[2]) - value
            else:
                return value
        if charas[8] == "acc":
            if int(charas[6]) > value:
                return int(charas[2]) - value
            else:
                return value
    if "<" in instruction:
        if charas[6] == "acc":
            if value < int(charas[8]):
                return int(charas[2]) - value
            else:
                return value
        if charas[8] == "acc":
            if int(charas[6]) < value:
                return int(charas[2]) - value
            else:
                return value
    return int(charas[2]) - value


def do_plus(instruction, value):
    charas = instruction.split(" ")
    if ">" in instruction:
        if charas[6] == "acc":
            if value > int(charas[8]):
                return int(charas[4]) + value
            else:
                return value
        if charas[8] == "acc":
            if int(charas[6]) > value:
                return int(charas[4]) + value
            else:
                return value
    if "<" in instruction:
        if charas[6] == "acc":
            if value < int(charas[8]):
                return int(charas[4]) + value
            else:
                return value
        if charas[8] == "acc":
            if int(charas[6]) < value:
                return int(charas[4]) + value
            else:
                return value
    return int(charas[4]) + value


def part1(data, begin_value=2026):
    result = begin_value
    for instruction in data:
        if "+" in instruction:
            result = do_plus(instruction, result)
        else:
            result = do_minus(instruction, result)
    return result


def part2(data):
    result = 0
    possible_values = [(2026, 2026)]
    instructions = [x for x in reversed(data)]
    i = 0
    my_max = len(instructions)
    for instruction in instructions:
        new_possible = []
        operator, value = None, None
        charas = instruction.split(" ")
        if "<" in instruction:
            operator = "<"
            value = int(charas[8])
        if ">" in instruction:
            operator = ">"
            value = int(charas[8])
        to_add_minus = 0
        if "+" in instruction:
            to_add_minus = int(charas[4])
        else:
            to_add_minus = int(charas[2])

        for left, right in possible_values:
            if "+" in instruction:
                prevleft, prevright = left - to_add_minus, right - to_add_minus
            else:
                # if we have a range lik 100, 200, and toaddminust is 150, then 150 - 200 will be smaller and 150 -100 will be bigger so we swap the range
                prevleft, prevright = to_add_minus - right, to_add_minus - left

            if operator is not None:
                if operator == "<":
                    # our right value should be smaller than the value in acc < value
                    prevright_condition = min(prevright, value - 1)
                    prevleft_condition = prevleft
                else:
                    # our left value should be bigger than the value in acc > value
                    prevleft_condition = max(prevleft, value + 1)
                    prevright_condition = prevright
            else:
                prevright_condition = prevright
                prevleft_condition = prevleft

            # if this returns a valid interval, we add it to our possible ids list
            if prevleft_condition <= prevright_condition:
                new_possible.append((prevleft_condition, prevright_condition))

            # if it is not valid,
            if operator is not None:
                # this is if the value does not get through the condition, it can be all these values
                if operator == "<":
                    prevleft_condition = max(left, value)
                    prevright_condition = right
                else:
                    prevleft_condition = left
                    prevright_condition = min(right, value)

                if prevleft_condition <= prevright_condition:
                    new_possible.append((prevleft_condition, prevright_condition))

        # we merge the ranges
        new_possible.sort()
        new_new_possible = []
        for x, y in new_possible:
            if len(new_new_possible) == 0:
                new_new_possible = [(x, y)]
            else:
                previous_x, previous_y = new_new_possible[-1]
                # if there is overlap, so [412, 440] and [430, 435]: and we know it's sorted
                if x <= previous_y + 1:
                    new_max = max(previous_y, y)
                    new_new_possible[-1] = (previous_x, new_max)
                else:
                    new_new_possible.append((x, y))
        possible_values = new_new_possible[:]
        # i += 1
        # print(f"at instruction {i} of {my_max}")
    for one, two in possible_values:
        result += two - one + 1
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
