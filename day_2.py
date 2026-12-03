WAYPOINTS = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def distance(start, end):
    return (end - start) % 6 or 6


with open("day_2.txt") as file:
    program = tuple(WAYPOINTS[char] for char in file.readline().strip())

part_1 = 0
current_waypoint = 1
for waypoint in program:
    part_1 += distance(current_waypoint, waypoint)
    current_waypoint = waypoint

print(f"Part 1: {part_1}")

part_2 = 0
current_waypoint = 1
waypoint_counts = {waypoint: program.count(waypoint) for waypoint in set(program)}
while waypoint_counts:
    furthest_waypoint = max(waypoint_counts.keys(), key=lambda waypoint: distance(current_waypoint, waypoint))
    part_2 += distance(current_waypoint, furthest_waypoint)
    waypoint_counts[furthest_waypoint] -= 1
    if waypoint_counts[furthest_waypoint] == 0:
        del waypoint_counts[furthest_waypoint]
    current_waypoint = furthest_waypoint

print(f"Part 2: {part_2}")
