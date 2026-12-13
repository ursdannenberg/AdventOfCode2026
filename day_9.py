PRINT_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def add_traces(mainboard):
    hash_mainboard = 0
    while hash_mainboard != hash(frozenset(mainboard.items())):
        hash_mainboard = hash(frozenset(mainboard.items()))

        for trace in (trace for trace in mainboard if mainboard[trace] == "."):
            left = (trace[0] - 1, trace[1])
            top = (trace[0], trace[1] - 1)
            right = (trace[0] + 1, trace[1])
            bottom = (trace[0], trace[1] + 1)

            no_left, no_top, no_right, no_bottom = False, False, False, False
            yes_left, yes_top, yes_right, yes_bottom = False, False, False, False
            if left not in mainboard or mainboard[left] in ("|", "J", "7"):
                no_left = True
            elif mainboard[left] in ("-", "F", "L"):
                yes_left = True
            if top not in mainboard or mainboard[top] in ("-", "J", "L"):
                no_top = True
            elif mainboard[top] in ("|", "F", "7"):
                yes_top = True
            if right not in mainboard or mainboard[right] in ("|", "F", "L"):
                no_right = True
            elif mainboard[right] in ("-", "J", "7"):
                yes_right = True
            if bottom not in mainboard or mainboard[bottom] in ("-", "F", "7"):
                no_bottom = True
            elif mainboard[bottom] in ("|", "J", "L"):
                yes_bottom = True

            if (no_left and no_top) or (yes_bottom and yes_right):
                mainboard[trace] = "F"
            if (no_left and no_right) or (yes_top and yes_bottom):
                mainboard[trace] = "|"
            if (no_left and no_bottom) or (yes_top and yes_right):
                mainboard[trace] = "L"
            if (no_top and no_bottom) or (yes_left and yes_right):
                mainboard[trace] = "-"
            if (no_top and no_right) or (yes_left and yes_bottom):
                mainboard[trace] = "7"
            if (no_bottom and no_right) or (yes_left and yes_top):
                mainboard[trace] = "J"

    return mainboard


def compute_print_time(mainboard):
    print_time = 0
    for trace in (trace for trace in mainboard if mainboard[trace] != "."):
        print_time += (1 + trace[0] * 1000 + trace[1]) * PRINT_TIMES[mainboard[trace]]
    return print_time


mainboard = {}
with open("day_9.txt") as file:
    for y, line in enumerate(file.read().splitlines()):
        for x, char in enumerate(line):
            if char != "#":
                mainboard[(x, y)] = char

mainboard = add_traces(mainboard)
print(f"Part 1: {compute_print_time(mainboard)}")

