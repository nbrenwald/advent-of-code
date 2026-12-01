from pathlib import Path


def solve(text):
    """Dummy task: add up the numbers, one per line."""
    numbers = [int(line) for line in text.splitlines() if line.strip()]
    return sum(numbers)


if __name__ == "__main__":
    # Find the data next to this script, wherever you run it from.
    folder = Path(__file__).parent

    # Check the small sample against a known answer first.
    sample = (folder / "sample.txt").read_text()
    sample_result = solve(sample)
    assert sample_result == 6, f"Expected 6, got {sample_result}"
    print(f"Sample passed: {sample_result}")

    # Then run the same function on a second dummy dataset.
    test_data = (folder / "test.txt").read_text()
    print(f"Test data result: {solve(test_data)}")
