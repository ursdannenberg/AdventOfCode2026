from itertools import combinations


def distance(first, second):
    return (first[0] - second[0]) * (first[0] - second[0]) + (first[1] - second[1]) * (first[1] - second[1])


with open("day_3.txt") as file:
    trees = tuple((x, y) for y, line in enumerate(file) for x, char in enumerate(line) if char == "#")

part_1 = 0
part_2 = 0
# If four trees form a square, the shorter four of the pairwise sorted distances
# (between adjacent points) and the longer two (diagonals) are equal.
for i, first in enumerate(trees):
    for j, second in enumerate(trees[i + 1:]):
        for k, third in enumerate(trees[i + j + 2:]):
            # Exclude triplets of trees that cannot form a square
            distances = [distance(a, b) for a, b in combinations((first, second, third), 2)]
            distances.sort()
            if distances[0] != distances[1]:
                continue
            for fourth in trees[i + j + k + 3:]:
                # Check if quadruplet of trees forms a square
                distances = [distance(a, b) for a, b in combinations((first, second, third, fourth), 2)]
                distances.sort()
                if distances[0] == distances[1] == distances[2] == distances[3] and distances[4] == distances[5]:
                    part_2 += 1
                    # Only grid-aligned squares for part 1, that is x- or y-coordinate must each be equal
                    # for a pair among three of the four trees
                    if all(
                        first[coordinate] == second[coordinate]
                        or second[coordinate] == third[coordinate]
                        or third[coordinate] == first[coordinate]
                        for coordinate in (0, 1)
                    ):
                        part_1 += 1

print(f"Part 1: {part_1}")
print(f"Part 2: {part_2}")