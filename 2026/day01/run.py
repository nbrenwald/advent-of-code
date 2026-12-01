from pathlib import Path
from collections import Counter

def compare(item1, item2):
    return item2[1] - item1[1]

def count_occurrences(text):
    numbers = [int(line) for line in text.splitlines() if line.strip()]
    return Counter(numbers)

def solve(text):
    """Find the 3 highest ranked ids."""
    sorted_counts = sorted(count_occurrences(text).items(), key=lambda item: item[1], reverse=True)
    return sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0]

def solve2(text):
    """Find the 3 lowest ranked ids."""
    sorted_counts = sorted(count_occurrences(text).items(), key=lambda item: item[1])
    return sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0]


if __name__ == "__main__":
    # Find the data next to this script, wherever you run it from.
    folder = Path(__file__).parent

    # Check the small sample against a known answer first.
    sample = (folder / "sample.txt").read_text()
    sample_result = solve(sample)
    solution = 186276
    assert sample_result == solution, f"Expected {solution}, got {sample_result}"
    print(f"Sample passed: {sample_result}")

    sample_result2 = solve2(sample)
    solution2 = 193050
    assert sample_result2 == solution2, f"Expected {solution2}, got {sample_result2}"
    print(f"Sample passed: {sample_result2}")

    # Then run the same function on a second dummy dataset.
    test_data = (folder / "test.txt").read_text()
    print(f"Test data result: {solve(test_data)}")

 # Then run the same function on a second dummy dataset.
    print(f"Test data result: {solve2(test_data)}")