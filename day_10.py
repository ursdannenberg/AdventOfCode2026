import heapq

DIRS = ((1, 0), (0, 1), (-1, 0), (0, -1))


def a_star(distances):
    visited = {tuple(ROBOTS): 0}
    heap = [(max(distances[robot] for robot in ROBOTS), 0, tuple(ROBOTS))]
    while heap:
        heuristic, steps, locations = heapq.heappop(heap)
        if heuristic == steps:
            return steps
        if steps > visited[locations]:
            continue
        for dir in DIRS:
            neighbours = tuple(tuple(location[i] + dir[i] for i in (0, 1)) for location in locations)
            new_locations = tuple(
                neighbour
                if neighbour in PATHS
                else location
                for location, neighbour in zip(locations, neighbours, strict=True)
            )
            if visited.get(new_locations, steps + 2) > steps + 1:
                visited[new_locations] = steps + 1
                heuristic = max(distances[location] for location in new_locations)
                heapq.heappush(heap, (steps + 1 + heuristic, steps + 1, new_locations))


def bfs_shelters() -> None:
    distances = {}
    for shelter in SHELTERS:
        distances[shelter] = 0
        visited = {shelter}
        queue = [shelter]
        while queue:
            location = queue.pop(0)
            for dir in DIRS:
                neighbour = tuple(location[i] + dir[i] for i in (0, 1))
                if neighbour not in visited and neighbour in PATHS:
                    distances[neighbour] = distances[location] + 1
                    visited.add(neighbour)
                    queue.append(neighbour)
    return distances


ROBOTS, SHELTERS, PATHS = set(), set(), set()
part_1, part_2 = 1, 1
with open("day_10.txt") as file:
    for y, line in enumerate(file):
        if line == "\n":
            distances = bfs_shelters()
            part_1 *= sum(distances[robot] for robot in ROBOTS)
            part_2 *= a_star(distances)
            ROBOTS, SHELTERS, PATHS = set(), set(), set()
        for x, char in enumerate(line.strip()):
            match char:
                case "@":
                    ROBOTS.add((x, y))
                    PATHS.add((x, y))
                case "S":
                    SHELTERS.add((x, y))
                    PATHS.add((x, y))
                case ".":
                    PATHS.add((x, y))
                case _:
                    continue


distances = bfs_shelters()
print(f"Part 1: {part_1 * sum(distances[robot] for robot in ROBOTS)}")
print(f"Part 2: {part_2 * a_star(distances)}")
