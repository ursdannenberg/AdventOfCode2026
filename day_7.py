from z3 import Real, Solver, sat


def z3_solver(unknown):
    solver = Solver()

    for location in COORDINATES:
        location_x = Real(f"{location}_x")
        location_y = Real(f"{location}_y")
        solver.add(location_x == COORDINATES[location][0], location_y == COORDINATES[location][1])

    for relation in RELATIONS:
        location_x = Real(f"{relation[0]}_x")
        location_y = Real(f"{relation[0]}_y")
        solver.add(location_x > 0, location_y > 0)

        match relation[2]:
            case tuple():
                neighbour_x = Real(f"{relation[1]}_x")
                neighbour_y = Real(f"{relation[1]}_y")
                solver.add(
                    location_x == neighbour_x + relation[2][0],
                    location_y == neighbour_y + relation[2][1]
                )
            case str():
                first_x = Real(f"{relation[1]}_x")
                first_y = Real(f"{relation[1]}_y")
                second_x = Real(f"{relation[2]}_x")
                second_y = Real(f"{relation[2]}_y")
                solver.add(
                    2 * location_x == (first_x + second_x),
                    2 * location_y == (first_y + second_y)
                )

    if solver.check() != sat:
        return None

    model = solver.model()
    return model.eval(Real(f"{unknown}_x")), model.eval(Real(f"{unknown}_y"))


RELATIONS = set()
COORDINATES = {}
with open("day_7.txt") as file:
    for line in file.read().splitlines():
        match line:
            case _ if " at " in line:
                location, coordinates = line.split(" is "
                                                "at ")
                COORDINATES[location] = tuple(int(coordinate) for coordinate in coordinates.split(","))
            case _ if " between " in line:
                location, neighbours = line.split(" is between ")
                first, second = neighbours.split(" and ")
                RELATIONS.add((location, *neighbours.split(" and ")))
            case _ if " from " in line:
                location, relation = line.split(" is ")
                coordinates, neighbour = relation.split(" from ")
                RELATIONS.add(
                    (
                        location,
                        neighbour,
                        tuple(
                            int(coordinate.strip("+"))
                            for coordinate in coordinates.split(",")
                        ),
                    )
                )

print(f"Part 1: {z3_solver("SHOVEL")}")
print(f"Part 2: {z3_solver("X")}")

