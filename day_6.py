from collections import defaultdict

connections = defaultdict(set)
with open("day_6.txt") as file:
    for line in file.read().splitlines():
        start = int(line.split("-")[0])
        ends = {int(end) for end in line.split("-")[1].split(",")}
        connections[start].update(ends)
        for end in ends:
            connections[end].add(start)

lights = set(connections.keys())
# Exclude all lights on the edge of the grid
excluded = {light for light in lights if len(connections[light]) < 4}
print(sorted({light for light in lights if len(connections[light]) == 2}))
# Exclude layer after layer inwards
while len(lights - excluded) > 1:
    excluded.update({connection for light in excluded for connection in connections[light]})
print(f"Part 1: {lights - excluded}")
