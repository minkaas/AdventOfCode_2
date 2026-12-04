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


def check_repeating(barcode):
    for i in range(1, len(barcode)):
        if (barcode[:i] * len(barcode))[:len(barcode)] == barcode:
            return i
    return len(barcode)


def part1(data):
    result = 0
    for barcode in data:
        if 0 in barcode:
            in_code = []
            for i in range(1, 7):
                if i in barcode:
                    in_code.append(i)
            if in_code == [] or len(in_code) == 1:
                result += 1
            else:
                done = False
                for i in range(len(in_code), len(barcode) // 2 + 1):
                    could = True
                    start = barcode[:i]
                    end = barcode[i:i+i]
                    if len(barcode) > i * 3:
                        for j in range(i+i, len(barcode)):
                            if end[j % i] != barcode[j]:
                                if end[j % i] == 0 or barcode[j] == 0:
                                    end[j % i] += barcode[j]
                                else:
                                    could = False
                    else:
                        extra_ending = barcode[i+i:]
                        for j in range(0, len(extra_ending)):
                            if end[j] != extra_ending[j]:
                                if end[j] == 0 or extra_ending[j] == 0:
                                    end[j] += extra_ending[j]
                                else:
                                    could = False
                    for j in range(0, len(start)):
                        if start[j] != 0 and end[j] != 0:
                            if start[j] != end[j]:
                                could = False
                                break
                    if could:
                        result += i
                        done = True
                        break
                if not done:
                    for i in range(len(barcode) // 2 + 1, len(barcode)):
                        start = barcode[:i]
                        end = barcode[i:]
                        possible = True
                        new = [0] * len(start)
                        for j in range(0, len(end)):
                            if start[j] != 0 and end[j] != 0:
                                if start[j] != end[j]:
                                    possible = False
                        if possible:
                            result += i
                            break
                    if not possible:
                        result += len(barcode)
        else:
            # check for repetition
            result += check_repeating(barcode)
    return result


def part2(data):
    result = 0
    new_data = list(itertools.chain.from_iterable(data))
    for i in range(6, len(new_data) // 2 + 1):
        could = True
        start = new_data[:i]
        end = new_data[i:i + i]
        for j in range(i + i, len(new_data)):
            if end[j % i] != new_data[j]:
                if end[j % i] == 0 or new_data[j] == 0:
                    end[j % i] += new_data[j]
                else:
                    could = False
                    break
        if could:
            return i
    for i in range(len(new_data) // 2 + 1, len(new_data)):
        possible = True
        start = new_data[:i]
        end = new_data[i:]
        for j in range(0, len(end)):
            if start[j] != 0 and end[j] != 0:
                if start[j] != end[j]:
                    possible = False
                    break
        if possible:
            return i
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
