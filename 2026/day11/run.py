from pathlib import Path
from z3 import *

def calculate(acc, line):
    if "acc = acc + " in line:
        line = line.replace("acc = acc + ", "")
        if " if acc > " in line:
            s = line.split(" if acc > ")
            acc = acc + int(s[0]) if acc > int(s[1]) else acc
        elif " if acc < " in line:
            s = line.split(" if acc < ")
            acc = acc + int(s[0]) if acc < int(s[1]) else acc
        else:
            acc = acc + int(line)
    elif "acc = " in line:
        line = line.replace("acc = ", "")
        line = line.replace(" - acc", "")
        if " if acc > " in line:
            s = line.split(" if acc > ")
            acc = int(s[0]) - acc if acc > int(s[1]) else acc
        elif " if acc < " in line:
            s = line.split(" if acc < ")
            acc = int(s[0]) - acc if acc < int(s[1]) else acc
        else:
            acc = int(line) - acc
    return acc

def solve(text, acc):
    for line in text.splitlines():
        acc = calculate(acc, line)
    return acc

def add_instruction(solver, line, i, symbols):
    if "acc = acc + " in line:
        line = line.replace("acc = acc + ", "")
        if " if acc > " in line:
            s = line.split(" if acc > ")
            solver.add(Or(And(symbols[i] == symbols[i-1] + int(s[0]), symbols[i-1] > int(s[1])), And(symbols[i] == symbols[i-1], symbols[i-1] <= int(s[1]))))
        elif " if acc < " in line:
            s = line.split(" if acc < ")
            solver.add(Or(And(symbols[i] == symbols[i - 1] + int(s[0]), symbols[i - 1] < int(s[1])),
                     And(symbols[i] == symbols[i - 1], symbols[i - 1] >= int(s[1]))))
        else:
            solver.add(symbols[i] == symbols[i - 1] + int(line))

    elif "acc = " in line:
        line = line.replace("acc = ", "")
        line = line.replace(" - acc", "")
        if " if acc > " in line:
            s = line.split(" if acc > ")
            solver.add(Or(And(symbols[i] == int(s[0]) - symbols[i-1],  symbols[i-1] > int(s[1])), And(symbols[i] == symbols[i-1], symbols[i-1] <= int(s[1]))))
        elif " if acc < " in line:
            s = line.split(" if acc < ")
            solver.add(Or(And(symbols[i] == int(s[0]) - symbols[i - 1], symbols[i - 1] < int(s[1])),
                          And(symbols[i] == symbols[i - 1], symbols[i - 1] >= int(s[1]))))

        else:
            solver.add(symbols[i] == int(line) - symbols[i - 1])


def solve2(text):
    count_instructions = len(text.splitlines())
    symbols_str = "acc"
    for i in range(count_instructions):
        symbols_str  = symbols_str + f" x{i}"

    print(symbols_str)
    s = Solver()
    symbols = Ints(symbols_str)
    print(symbols)
    #acc, a, b, c, d, e, f, g, h, i, j, k, l = Ints("acc a b c d, e, f, g, h, i, j, k, l")

    for i, instruction in enumerate(text.splitlines()):
        print(instruction)
        add_instruction(s, instruction, i+1, symbols)
    s.add(symbols[i+1] == 2026)
    print(s)


    # Find solution
    result = s.check()
    if result != z3.sat:
        raise ValueError(f"Solver could not find a solution: {result}")


    solutions = 0
    while s.check() == z3.sat:
        solutions += 1
        result = s.model()
        print(f"found solution: {result[symbols[0]]} number of solutions: {solutions}")
        s.add(symbols[0] != result[symbols[0]])
    return solutions

def gt_interval(interval, pivot):
    # acc = acc + int(s[0]) if acc > int(s[1]) else acc
    # create two intervals
    # (50,100)
    # > 49 (50, 49), (50, 100)
    # > 10 (50, 10) (50, 100)
    # >40 (50 , min(100, 40)) , ((max(41, 50),100)
    # >110 (50 , min(100, 110)) , ((max(111, 50),100) -> (50,100) and (111,100) <- invalid

    interval1 = (interval[0], min(interval[1], pivot), interval[2])
    interval2 = (max(pivot + 1, interval[0]), interval[1], interval[2])
    return interval1, interval2

def lt_interval(interval, pivot):
    # acc = acc + int(s[0]) if acc < int(s[1]) else acc
    # create two intervals
    # (50,100)
    # < 49 (50, 48), (max(49,50), 100)
    # < 10 (50, 9) (max(10,50), 100)
    # < 55 (50 , 54) , ((max(55, 50),100)
    # <110 (50 , min(109, 110) , ((max(110, 50),100) -> (50,100) and (111,100) <- invalid

    interval1 = (interval[0], min(pivot - 1, interval[1]), interval[2])
    interval2 = (max(pivot, interval[0]), interval[1], interval[2])
    return interval1, interval2

def get_intervals(instruction, intervals):
    result = []
    for interval in intervals:
        line = instruction
        if "acc = acc + " in line:
            line = line.replace("acc = acc + ", "")
            if " if acc > " in line:
                s = line.split(" if acc > ")
                interval1, interval2 = gt_interval(interval, int(s[1]))
                if interval1[0] <= interval1[1]:
                    result.append(interval1)
                if interval2[0] <= interval2[1]:
                    result.append((interval2[0] +int(s[0]), interval2[1]+ int(s[0]), interval2[2]))

            elif " if acc < " in line:
                s = line.split(" if acc < ")
                # (50,100)
                # #< 50 (dont split),
                # <51 (do split) (50,50), (51,100) do split,
                # <101 don splut-> (50, 100) , (101,100)->invalid

                interval1, interval2 = lt_interval(interval, int(s[1]))
                if interval1[0] <= interval1[1]:
                    result.append((interval1[0] + int(s[0]), interval1[1]+ int(s[0]), interval1[2]))
                if interval2[0]<= interval2[1]:
                    result.append(interval2)

                #acc = acc + int(s[0]) if acc < int(s[1]) else acc
            else:
                result.append((interval[0] +int(line), interval[1] + int(line),interval[2]))
                #acc = acc + int(line)

        elif "acc = " in line:
            line = line.replace("acc = ", "")
            line = line.replace(" - acc", "")
            if " if acc > " in line:
                s = line.split(" if acc > ")
                interval1, interval2 = gt_interval(interval, int(s[1]))
                if interval1[0] <= interval1[1]:
                    result.append(interval1)
                if interval2[0] <= interval2[1]:
                    result.append((int(s[0]) - interval2[1], int(s[0])-interval2[0], interval2[2]))
                #acc = int(s[0]) - acc if acc > int(s[1]) else acc
            elif " if acc < " in line:
                s = line.split(" if acc < ")
                interval1, interval2 = lt_interval(interval, int(s[1]))
                if interval1[0] <= interval1[1]:
                    result.append((int(s[0]) - interval1[1], int(s[0]) - interval1[0], interval1[2]))
                if interval2[0] <= interval2[1]:
                    result.append(interval2)
            else:
                #acc = int(line) - acc
                result.append((int(line)- interval[1], int(line) -interval[0], interval[2]))
    print(result)
    result2 = {}
    for i in result:
        if (i[0], i[1]) not in result2:
            result2[(i[0], i[1])] = i[2]
        else:
            result2[(i[0], i[1])] +=i[2]

    result3 = []
    for key in result2.keys():
        result3.append((key[0], key[1], result2[key]))

    print(result3)
    return result3


def solve3(text):
    # Start with a really big range. Add that to a list.
    # then for each instruction, work out if the range  needs to be split, modofied.
    # At the end , count all the ranges that have 2026 in them

    # I hope this is wider than i need but small enough to not overflow. the 3rd number counts the number of times we have 2026
    start_range = (-9999999999999999, 9999999999999999, 1)

    intervals = [start_range]

    for i, instruction in enumerate(text.splitlines()):
        print(instruction, i, len(intervals))
        intervals = get_intervals(instruction, intervals)

    count = 0
    for interval in intervals:
        if interval[0]<=2026 <= interval[1]:
            count += interval[2]

    return count





if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    expected_part1 = 3545
    expected_part2 = 40

    sample_result = solve(sample, 2026)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data, 2026)}")

    sample_result2 = solve3(sample)
    if expected_part2 is not None:
        assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    print(f"Part 2 sample: {sample_result2}")
    print(f"Part 2 answer: {solve3(test_data)}")

