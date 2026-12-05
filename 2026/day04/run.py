from pathlib import Path
from collections import deque


def get_candidates_2(bases, c):
    result = []
    for base in bases:
        if c != "?":
            result.append(base+c)
        else:
            result.append(base + 'r')
            result.append(base + 'o')
            result.append(base + 'y')
            result.append(base + 'g')
            result.append(base + 'b')
            result.append(base + 'v')
    return result

def get_candidates(line):
    d = [""]
    result = deque()
    for c in range(0, len(line)-1):
        d = get_candidates_2(d, line[c])
        for elem in d:
            result.append(elem)
    print(result)
    return result

def find_minimum_instruction(line):
    candidates = get_candidates(line)
    #for each candidate, see if it works
    while candidates:
        candidate = candidates.popleft()
        result = True
        for c in range(0, len(line)):
            pos = (c) % len(candidate)
            if not (line[c] == candidate[pos] or line[c] == '?'):
                result = False
                break
        if result:
            return len(candidate)
    return len(line)

def split_lines_by_length(line, length):
    result = []
    for i in range(0, len(line), length):
        result.append(line[i:i+length])
    return result


def validate_instructions(instructions):
    for i in range(0, len(instructions[0])):
        s = set()
        for instruction in instructions:
            if i < len(instruction) and instruction[i] != '?':
                s.add(instruction[i])
        if len(s) >1:
            return False
    return True

def find_minimum_instruction3(line):
    print(line)

    for i in range(1, len(line)):
        #print(f"trying lengths of {i}")
        split_lines = split_lines_by_length(line, i)
        print(split_lines)
        valid = validate_instructions(split_lines)
        print(valid)
        if valid:
            return i
    return len(line)


def find_minimum_instruction2(line):
    print(line)
    d = deque()
    if line[0] != "?":
        d.append((line[0],1))
    else:
        d.append(('r',1))
        d.append(('o',1))
        d.append(('y',1))
        d.append(('g',1))
        d.append(('b',1))
        d.append(('v',1))



    #for each candidate, see if it works
    while d:
        (candidate,i) = d.popleft()
        print(candidate)
        result = True
        for c in range(0, len(line)):
            pos = (c) % len(candidate)
            #print(f"c={c}, pos={pos}, check={line[c]}=={candidate[pos]}")
            if not (line[c] == candidate[pos] or line[c] == '?'):
                #print("try another")
                if i < len(line):
                    if line[i] != "?":
                        d.append((candidate+line[i], i+1))
                    else:
                        d.append((candidate+'r', i+1))
                        d.append((candidate+'o', i+1))
                        d.append((candidate+'y', i+1))
                        d.append((candidate+'g', i+1))
                        d.append((candidate+'b', i+1))
                        d.append((candidate+'v', i+1))
                result = False
                break
        if result:
            print(len(candidate))
            return len(candidate)
    return len(line)



def solve(text):
    combined_result = 0
    for line in text.splitlines():
        print(f"checking {line}")
        combined_result += find_minimum_instruction(line)
    return combined_result


def solve2(text):
    return find_minimum_instruction2("".join(text.splitlines()))

def solve3(text):
    return find_minimum_instruction3("".join(text.splitlines()))


if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    # Replace None with each expected sample answer when you know it.
    expected_part1 = 31
    expected_part2 = 16

    sample_result = solve(sample)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data)}")

    sample_result2 = solve3(sample)
    if expected_part2 is not None:
        assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    print(f"Part 2 sample: {sample_result2}")
    print(f"Part 2 answer: {solve3(test_data)}")
