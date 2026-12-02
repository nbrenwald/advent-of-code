from pathlib import Path


def solve(text):
    pass


def solve2(text):
    pass


if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    # Replace None with each expected sample answer when you know it.
    expected_part1 = None
    expected_part2 = None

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
