from pathlib import Path

base_transform=[[0,1],
                [+1,+1],
                [+1,0]]

rotation=[[1,-1],
                [0,-2],
                [-1,-1]]

base_grid = [['.','.','.','.','.'],
        ['.','.','.','.','.'],
        ['.','.','.','.','.'],
        ['.','.','.','.','.'],
        ['.','.','.','.','.']]

def get_base_grid():
    return [['.','.','.','.','.','.','.','.','.','.'],
        ['.','.','.','.','.','.','.','.','.','.'],
        ['.','.','.','.','.','.','.','.','.','.'],
        ['.','.','.','.','.','.','.','.','.','.'],
        ['.','.','.','.','.','.','.','.','.','.'],
            ['.','.','.','.','.','.','.','.','.','.'],
            ['.','.','.','.','.','.','.','.','.','.'],
            ['.','.','.','.','.','.','.','.','.','.'],
            ['.','.','.','.','.','.','.','.','.','.'],
            ['.','.','.','.','.','.','.','.','.','.']]

def get_corners(tree, scale, rotate):
    corner2 = (tree[0] + base_transform[0][0] * scale + rotation[0][0] * rotate,
               tree[1] + base_transform[0][1] * scale + rotation[0][1] * rotate)
    corner3 = (tree[0] + base_transform[1][0] * scale + rotation[1][0] * rotate,
               tree[1] + base_transform[1][1] * scale + rotation[1][1] * rotate)
    corner4 = (tree[0] + base_transform[2][0] * scale + rotation[2][0] * rotate,
               tree[1] + base_transform[2][1] * scale + rotation[2][1] * rotate)
    return corner2, corner3, corner4

def print_trees(corner1, corner2, corner3, corner4):
    grid = get_base_grid()
    print(f"corner1={corner1}")
    print(f"corner2={corner2}")
    print(f"corner3={corner3}")
    print(f"corner4={corner4}")
    if (corner1[0] < len(grid) and corner1[1] < len(grid[0])
            and corner2[0] < len(grid) and corner2[1] < len(grid[0])
            and corner3[0] < len(grid) and corner3[1] < len(grid[0])
            and corner4[0] < len(grid) and corner4[1] < len(grid[0])):
        grid[corner1[0]][corner1[1]] = 'S'
        grid[corner2[0]][corner2[1]] = '#'
        grid[corner3[0]][corner3[1]] = '#'
        grid[corner4[0]][corner4[1]] = '#'

        print("\n")
        for row in grid:
            print("".join(row))

def solve(text):
    result = 0
    trees = set()


    for i, line in enumerate(text.splitlines()):
        for j, letter in enumerate(line):
            if letter == "#":
                trees.add((i, j))

    for tree in trees:
        for scale in range(1, j+1):
            corner2, corner3, corner4 = get_corners(tree, scale, 0)
            if all(corners in trees for corners in [corner2, corner3, corner4]):
                result +=1
    return result


def solve2(text):
    result = 0
    trees = set()
    for i, line in enumerate(text.splitlines()):
        for j, letter in enumerate(line):
            if letter == "#":
                trees.add((i, j))

    for tree in trees:
        for scale in range(1, i+1):
            rotate = 0;

            corner1 = (tree[0], tree[1])
            corner2,corner3, corner4 = get_corners(tree, scale, rotate)
            #print_trees(corner1, corner2, corner3, corner4)

            if all(corners in trees for corners in [corner2, corner3, corner4]):
                result += 1

            rotate += 1;
            while (tree[1]+base_transform[0][1]*scale+ rotation[0][1]*rotate != tree[1]):

                corner1 = (tree[0], tree[1])
                corner2,corner3, corner4 = get_corners(tree, scale, rotate)
                #print_trees(corner1, corner2, corner3, corner4)

                if all(corners in trees for corners in [corner2, corner3, corner4]):
                    result += 1
                rotate += 1
    return result


if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    # Replace None with each expected sample answer when you know it.
    expected_part1 = 91
    expected_part2 = 196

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