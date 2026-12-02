from pathlib import Path
from collections import Counter

graph = {'r': 'o',
             'o': 'y',
             'y': 'g',
             'g': 'b',
             'b': 'v',
             'v': 'r'}

def count_steps(start, end):
    position = graph[start]
    result = 1
    while(position != end):
        result += 1
        position = graph[position]
    return result

def solve(text):
    position = 'r'
    steps = 0
    for char in text:
        steps += 1
        position = graph[position]
        while(position != char):
            steps += 1
            position = graph[position]

    return steps

def solve2(text):
    counts = Counter(text)
    current_position = 'r'
    result = 0

    while(counts):
        max_steps = 0
        max_position = 'r'
        for key in counts:
            s =count_steps(current_position, key)
            if s > max_steps:
                max_steps = s
                max_position = key
        counts[max_position] -= 1
        result += max_steps
        current_position = max_position
        if counts[max_position] == 0:
            del counts[max_position]

    return result





if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    # Replace None with each expected sample answer when you know it.
    expected_part1 = 16
    expected_part2 = 32

    sample_result = solve(sample)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data)}")

    sample_result2 = solve2(sample)
    if expected_part2 is not None:
        assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    print(f"Part 2 sample: {sample_result2}")
    print(f"Part 2 answer: {solve2(test_data)}")
