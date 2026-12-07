from collections import deque
from pathlib import Path
import z3


def solve(text):
    queue = deque()
    coordinates = {}
    for line in text.splitlines():
        queue.append(line)

    while queue:
        instruction = queue.popleft()
        location = instruction.split(" is ")[0]
        if "is at" in instruction:
            c = instruction.split(" is at ")[1].split(",")
            print(instruction, c)
            coordinates[location] = (int(c[0]),int(c[1]))
        elif "is between" in instruction:
            start = instruction.split(" is between ")[1].split(" and ")[0]
            end = instruction.split(" is between ")[1].split(" and ")[1]
            print(instruction, start, end)
            if start in coordinates and end in coordinates:
                coordinates[location] = ((coordinates[start][0] + coordinates[end][0])/2, (coordinates[start][1] + coordinates[end][1])/2)
            else:
                queue.append(instruction)

        elif "is" in instruction and "from" in instruction:
            offset = instruction.split(" is ")[1].split(" from ")[0].split(",")
            offset_node = instruction.split(" is ")[1].split(" from ")[1]
            print(instruction, offset, offset_node)
            if offset_node in coordinates:
                coordinates[location] = (int(offset[0])+coordinates[offset_node][0],int(offset[1])+coordinates[offset_node][1])
            else:
                queue.append(instruction)

        if 'SHOVEL' in coordinates:
            return coordinates['SHOVEL']#C is -91,+60 from D

        print(coordinates)

def solve2(text):
    queue = deque()
    coordinates = {}
    for line in text.splitlines():
        queue.append(line)

    i =0
    while queue and i<1000:
        i+=1
        instruction = queue.popleft()
        location = instruction.split(" is ")[0]
        if "is at" in instruction:
            c = instruction.split(" is at ")[1].split(",")
            print(instruction, c)
            coordinates[location] = (int(c[0]),int(c[1]))
        elif "is between" in instruction:
            start = instruction.split(" is between ")[1].split(" and ")[0]
            end = instruction.split(" is between ")[1].split(" and ")[1]
            print(instruction, start, end)
            if start in coordinates and end in coordinates:
                coordinates[location] = ((coordinates[start][0] + coordinates[end][0])/2, (coordinates[start][1] + coordinates[end][1])/2)
            else:
                queue.append(instruction)

        elif "is" in instruction and "from" in instruction:
            offset = instruction.split(" is ")[1].split(" from ")[0].split(",")
            offset_node = instruction.split(" is ")[1].split(" from ")[1]
            print(instruction, offset, offset_node)
            if offset_node in coordinates:
                coordinates[location] = (int(offset[0])+coordinates[offset_node][0],int(offset[1])+coordinates[offset_node][1])
            else:
                queue.append(instruction)

        if 'PGDNWP' in coordinates:
            return coordinates['PGDNWP']#C is -91,+60 from D


def solve3(text):
    solver = z3.Solver()
    coordinates = {}

    def get_coordinates(name):
        if name not in coordinates:
            coordinates[name] = z3.Reals(f"{name}_x {name}_y")
        return coordinates[name]

    for line in text.splitlines():
        name, instruction = line.split(" is ")
        x, y = get_coordinates(name)

        if instruction.startswith("at "):
            x_value, y_value = map(int, instruction[3:].split(","))
            solver.add(x == x_value)
            solver.add(y == y_value)
        elif " from " in instruction:
            offset, reference = instruction.split(" from ")
            dx, dy = map(int, offset.split(","))
            reference_x, reference_y = get_coordinates(reference)

            solver.add(x == reference_x + dx)
            solver.add(y == reference_y + dy)
        elif instruction.startswith("between "):
            start, end = instruction[8:].split(" and ")
            start_x, start_y = get_coordinates(start)
            end_x, end_y = get_coordinates(end)

            solver.add(2 * x == start_x + end_x)
            solver.add(2 * y == start_y + end_y)
    result = solver.check()
    if result != z3.sat:
        raise ValueError(f"Solver could not find a solution: {result}")

    model = solver.model()
    target_x, target_y = get_coordinates("X")

    return model.eval(target_x), model.eval(target_y)


if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    expected_part1 = (10185.0, 13797.0)
    expected_part2 = None

    sample_result = solve(sample)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data)}")

    #sample_result2 = solve2(sample)
    #if expected_part2 is not None:
    #    assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    #print(f"Part 2 sample: {sample_result2}")
    print(f"Part 2 answer: {solve3(test_data)}")
