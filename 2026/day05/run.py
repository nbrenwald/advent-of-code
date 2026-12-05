from collections import deque
from pathlib import Path
from itertools import product

def multiply(current, number):
    return str(int(current) * int(number))

def divide(current, number):
    return str(int(current) // int(number))


def append(current, number):
    if current == "0":
        return number
    return current + number

def octal(current):
    result = oct(int(current))[2:]
    return result

def replace(current, a, b):
    return current.replace(a,b)

def backspace(current):
    if len(current) == 1:
        return "0"
    return current[0:len(current)-1]

def solve_instructions2(start, instructions, i) -> int:
    result = start
    for instruction in instructions.split()[i:]:
        if instruction.isdigit():
            result = append(result, instruction)
        elif instruction == "bksp":
            result = backspace(result)
        elif instruction[0] == "*":
            result = multiply(result, instruction[1:])
        elif instruction[0] == "/":
            result = divide(result, instruction[1:])
        elif instruction == "oct":
            result = octal(result)
        else:
            s = instruction.split("->")
            result = replace(result, s[0], s[1])
    return int(result)

def solve_instructions(start, instructions, i) -> int:
    result = start
    for instruction in instructions[i:]:
        if instruction.isdigit():
            result = append(result, instruction)
        elif instruction == "bksp":
            result = backspace(result)
        elif instruction[0] == "*":
            result = multiply(result, instruction[1:])
        elif instruction[0] == "/":
            result = divide(result, instruction[1:])
        elif instruction == "oct":
            result = octal(result)
        else:
            s = instruction.split("->")
            result = replace(result, s[0], s[1])
        if int(result) >9999:
            return 10000000
    return int(result)

def solve(text):
    results = set()
    instructions =text.replace('[', '').replace(']','').split()
    options = list(product(instructions, repeat=3))
    for option in options:
        results.add(solve_instructions("0",option,0))
    print(results)
    return sum(results)

def solve2(text):
    results = set()
    queue = deque()
    cache = {}
    instructions = text.replace('[', '').replace(']', '').split()

    for instruction in instructions:
        if instruction.isdigit():
            queue.append([instruction])

    while queue:
        #take an instruction, evaluate. if less than 4 chars, record the value and add in new varients.
        instruction = queue.popleft()
        print(f"working on {instruction}")
        prefix = " ".join(instruction[0:len(instruction)-1])
        if " ".join(instruction[0:]) in cache:
            result = cache[" ".join(instruction[0:len(instruction)])]
        if prefix in cache:
            #print(f"cache hit key={prefix} result={cache[prefix]}")
            result = solve_instructions2(cache[prefix], " ".join(instruction), len(instruction)-1)
        else:
            result = solve_instructions2("0", " ".join(instruction), 0)

        #result = solve_instructions("0", instruction, 0)
        #print(f"result:{result}")

        if  result <= 9999 :

            results.add(result)
            cache[" ".join(instruction)] = str(result)
            for i in instructions:
                if i == 'bksp':
                    if result > 9:
                        if not str(result // 10) in cache:
                            new_instruction = list(instruction)
                            new_instruction.append(i)
                            queue.append(new_instruction)
                elif i.isdigit() or result !=0:
                    new_instruction = list(instruction)
                    new_instruction.append(i)
                    queue.append(new_instruction)
        print(f"total result: {sum(results)}")

    return sum(results)


def solve3(text):
    results = set()
    queue = deque()
    instructions = text.replace('[', '').replace(']', '').split()

    for instruction in instructions:
        if instruction.isdigit():
            queue.append([instruction])

    while queue:
        #take an instruction, evaluate. if less than 4 chars, record the value and add in new varients.
        instruction = queue.popleft()
        result = solve_instructions2("0", " ".join(instruction), 0)

        if  result <= 9999 :
            if result not in results:
                results.add(result)
                for i in instructions:
                    new_instruction = list(instruction)
                    new_instruction.append(i)
                    queue.append(new_instruction)

    return sum(results)


def solve4(text):
    results = set()
    queue = deque()
    instructions = text.replace('[', '').replace(']', '').split()

    queue.append("0")

    while queue:
        #take an instruction, evaluate. if less than 4 chars, record the value and add in new varients.
        display = queue.popleft()
        for instruction in instructions:
            result = solve_instructions2(display, instruction, 0)
            if result <= 9999 and result not in results:
                results.add(result)
                queue.append(str(result))

    return sum(results)


if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    # Replace None with each expected sample answer when you know it.
    expected_part1 = 4268
    expected_part2 = 35332647

    sample_result = solve(sample)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data)}")

    sample_result2 = solve4(sample)
    if expected_part2 is not None:
        assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    print(f"Part 2 sample: {sample_result2}")
    print(f"Part 2 answer: {solve4(test_data)}")
