from collections import deque
from pathlib import Path
from itertools import combinations




def print_array(arr):
    for row in arr:
        for element in row:
            print(element, end="")
        print("")
    print("")




def bfs2(arr, robots, shelters):

    # try each instruction

    queue = deque()
    queue.append((robots,0))
    visited = set()
    visited.add(tuple(robots))

    directions = [(1,0),(-1,0),(0,1),(0,-1)]
    moves = {}
    for i in range(0, len(arr)):
        for j in range(0, len(arr[i])):
            moves2 = {}
            for d in directions:
                moves2[d] = (i+d[0],j+d[1]) if (0<=i+d[0]<len(arr) and 0<=j+d[1]<len(arr[i + d[0]]) and arr[i+d[0]][j+d[1]] != '#') else (i,j)
            moves[(i,j)] = moves2


    while queue:
        (positions, d) = queue.popleft()
        #print(f"positions={positions}, d={d}")

        #check if they are all in Shelter, return distance
        if positions == shelters:
            return d

        for direction in directions:
            next_position = [moves[(i,j)][direction] for (i,j) in positions ]
            if next_position != positions and tuple(next_position) not in visited:
                queue.append((next_position, d + 1))
                visited.add(tuple(next_position))




def bfs(arr, robot, shelters):
    queue = deque()
    queue.append((robot,0))
    visited = {}
    visited[robot] = 0

    while queue:
        ((i,j),d) = queue.popleft()
        if (i,j) in shelters:
            return d
        if i >0 and arr[i-1][j] != '#':
            if not (i-1,j) in visited:
                queue.append(((i-1,j),d+1))
                visited[(i-1,j)] = d+1
        if j >0 and arr[i][j-1] != '#':
            if not (i, j-1) in visited:
                queue.append(((i, j - 1), d + 1))
                visited[(i,j-1)] = d+1
        if i <len(arr)-1 and arr[i+1][j] != '#':
            if not (i+1,j) in visited:
                queue.append(((i+1,j),d+1))
                visited[(i+1,j)] = d+1
        if j <len(arr[i])-1 and arr[i][j+1] != '#':
            if not (i,j+1) in visited:
                queue.append(((i,j+1),d+1))
                visited[(i,j+1)] = d+1
    return -1

def solve_map(text):
    array = []
    robots = []
    shelters = []
    for i, line in enumerate(text.splitlines(), 0):
        array.append(list(line))
        for j, char in enumerate(line):
            if char == "S":
                shelters.append((i, j))
            elif char == "@":
                robots.append((i, j))

    print_array(array)

    result = 0
    for robot in robots:

        min_distance = bfs(array, robot, shelters)
        print(f"robot={robot} min_distance ={min_distance}")
        result += min_distance

    print(result)

    return result

def solve(text):
    result = 1
    for t in text.split('\n\n'):
        result *= solve_map(t)
    return result





def solve2(text):
    result = 1
    for t in text.split('\n\n'):
        result *= solve_map2(t)
    return result

def solve_map2(text):
    array = []
    robots = []
    shelters = []
    for i, line in enumerate(text.splitlines(), 0):
        array.append(list(line))
        for j, char in enumerate(line):
            if char == "S":
                shelters.append((i, j))
            elif char == "@":
                robots.append((i, j))

    print_array(array)

    result = 0


    min_distance = bfs2(array, robots, shelters)
    print(f"robot={robots} min_distance ={min_distance}")
    result += min_distance

    print(result)

    return result


if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    expected_part1 = 48384
    expected_part2 = 11424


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
