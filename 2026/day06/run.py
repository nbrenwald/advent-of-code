from collections import deque
from pathlib import Path

def find_middle():
    return {6:2}

def bfs(graph, start):
    visited = set()
    result = {}
    queue = deque()
    queue.append((start,0))
    visited.add(start)

    while queue:

        v = queue.popleft()
        result[v[0]] = v[1]
        for neighbour in graph[v[0]]:
            if neighbour not in visited:
                queue.append((neighbour,v[1]+1))
                visited.add(neighbour)
    return result


def build_graph(text):
    graph = {}
    for l in text.splitlines():
        vertex, adj = l.split("-")
        adj_vertex = adj.split(",")
        for v in adj_vertex:
            if vertex in graph:
                if not v in graph[vertex]:
                    graph[vertex].append(v)
            else:
                graph[vertex] = adj.split(",")
            if v in graph:
                if not vertex in graph[v]:
                    graph[v].append(vertex)
            else:
                graph[v] = [vertex]
    return graph


def solve(text):
    graph = build_graph(text)

    corners = []
    for v in graph:
        if len(graph[v]) == 2:
            corners.append(v)


    print(graph)
    print(corners)

    result0 = bfs(graph, corners[0])
    print("completed")
    result1 = bfs(graph, corners[1])
    print("completed")
    result2 = bfs(graph, corners[2])
    print("completed")
    result3 = bfs(graph, corners[3])
    print("completed")

    for vertex in result0:
        if result0[vertex] == result1[vertex] == result2[vertex] == result3[vertex]:
            return int(vertex)

def get_coordinates(graph, corner, node):
    coordinates = {}
    coordinates[corner] = (0, 0)
    coordinates[node] = (0, 1)

    print(f"fixing node {node} at 0,1")
    queue = deque()
    queue.append((node, (0, 1)))

    while queue:
        n = queue.popleft()
        neighbours = graph[n[0]]
        for neighbour in neighbours:
            if neighbour not in coordinates and len(graph[neighbour]) == 3:
                coordinates[neighbour] = (0, n[1][1] + 1)
                queue.append((neighbour, (0, n[1][1] + 1)))
            elif neighbour not in coordinates and len(graph[neighbour]) == 2:
                coordinates[neighbour] = (0, n[1][1] + 1)

    for c in coordinates:
        queue.append((c, coordinates[c]))

    while queue:
        n = queue.popleft()
        neighbours = graph[n[0]]
        for neighbour in neighbours:
            if neighbour not in coordinates:
                coordinates[neighbour] = (n[1][0] +1, n[1][1])
                queue.append((neighbour, (n[1][0] +1, n[1][1])))

    return coordinates



def solve2(text):
    graph = build_graph(text)

    corners = []
    edges = []
    for v in graph:
        if len(graph[v]) == 2:
            corners.append(v)
        elif len(graph[v]) == 3:
            edges.append(v)

    print(len(graph))
    print(corners)
    print(edges)
    print(f"1 in edges: {"1" in edges} 2 in edges: {"2" in edges} 3 in edges: {"4" in edges} 2026 in edges: {"2026" in edges}")


    for corner in corners:
        print(f"fixing corner {corner} at 0,0")
        for node in graph[corner]:
            coordinates = get_coordinates(graph, corner, node)
            deltas = set()
            deltaX = coordinates['1'][0] - 47
            deltaY = coordinates['1'][1] - 30
            deltas.add((deltaX, deltaY))
            deltaX = coordinates['2'][0] - 29
            deltaY = coordinates['2'][1] - 59
            deltas.add((deltaX, deltaY))
            deltaX = coordinates['3'][0] - 56
            deltaY = coordinates['3'][1] - 35
            deltas.add((deltaX, deltaY))
            print(f"1 = {coordinates["1"]}, deltaX = {coordinates['1'][0] - 47}, deltaY = {coordinates['1'][1] - 30}")
            print(f"2 = {coordinates["2"]}, deltaX = {coordinates['2'][0] - 29}, deltaY = {coordinates['2'][1] - 59}")
            print(f"2 = {coordinates["3"]}, deltaX = {coordinates['3'][0] - 56}, deltaY = {coordinates['3'][1] - 35}")

            if len(deltas) == 1:
                return (coordinates['2026'][0] - deltaX, coordinates['2026'][1] - deltaY)


if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    # Replace None with each expected sample answer when you know it.
    expected_part1 = 6
    expected_part2 = None

    sample_result = solve(sample)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    #print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data)}")

    #sample_result2 = solve2(sample)
    if expected_part2 is not None:
        assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    #print(f"Part 2 sample: {sample_result2}")
    print(f"Part 2 answer: {solve2(test_data)}")
