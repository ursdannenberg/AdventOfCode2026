from math import isqrt


def _get_char(pos):
    while pos >= len(seed):
        # Step n appends n characters to the string,
        # that is number of characters added follows triangular number pattern (1, 3, 6, 10, 15, ...)
        # Use inverse triangular number formula to determine step character was appended,
        # then character's offset in step's block,
        # then, since block was reversed, character's position in non-reversed block
        pos = pos - len(seed)
        step = (isqrt(8 * pos + 1) + 1) // 2
        offset = pos - step * (step - 1) // 2
        pos = 2 * step - 2 - offset
    return seed[pos]


def get_password(start):
    return "".join(_get_char(position) for position in range(start - 1, start + length-1))


with open("day_8.txt") as file:
    seed = file.readline().strip().split(": ")[1]
    start = int(file.readline().split(": ")[1])
    length = int(file.readline().split(": ")[1])

print(f"Part 1: {get_password(start)}")
print(f"Part 2: {get_password(start + 100000000000000)}")