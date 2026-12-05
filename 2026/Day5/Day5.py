import pathlib
from time import time
from itertools import permutations
import re

def parse(puzzle_input):
    values = puzzle_input.split("\n")
    values = values[0].split(" ")
    data = []
    for value in values:
        data.append(value)
    return data


def apply_instruction(value, instruction):
    if instruction == "[bksp]":
        if len(value) == 1:
            return "0"
        else:
            return value[:-1]
    elif instruction == "[oct]":
        return str(oct(int(value)))[2:]
    elif len(instruction) > 4 and instruction[4].isdigit() and instruction[5] == "]":
        number1 = instruction[1]
        number2 = instruction[4]
        return str(int(value.replace(number1, number2)))
    elif instruction[1].isdigit():
        number = instruction[1]
        value += number
        return str(int(value))
    elif instruction[1] == "*":
        number = instruction[2]
        value = str(int(value) * int(number))
        return value
    elif instruction[1] == "/":
        number = instruction[2]
        value = str(int(value) // int(number))
        return value


def part1(data):
    all_uniques = set()
    data = data * 3
    perm = permutations(data, 3)
    start = []
    for instruction in data:
        if instruction[2] == "]" and instruction[1].isdigit():
            start.append(instruction)
        elif instruction[1] == "0" and instruction[3] == ">":
            start.append(instruction)
    for i in perm:
        value = "0"
        if i[0] in start:
            value = apply_instruction(value, i[0])
            value = apply_instruction(value, i[1])
            value = apply_instruction(value, i[2])
        all_uniques.add(int(value))
    result = sum(list(all_uniques))
    return result


def part2(data):
    all_uniques = set()
    stack = ["0"]
    result = 0
    while len(stack):
        current = stack.pop()
        if current in all_uniques:
            continue
        else:
            all_uniques.add(current)
            for instruction in data:
                new = apply_instruction(current, instruction)
                if new in all_uniques or len(new) > 4:
                    continue
                else:
                    stack.append(new)
    for numbers in list(all_uniques):
        result += int(numbers)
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
