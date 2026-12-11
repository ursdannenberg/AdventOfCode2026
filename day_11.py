def part_1():
    acc = 2026
    with open("day_11.txt") as file:
        for line in file.read().splitlines():
            instruction = line.split("acc = ")[1]
            if "if" in instruction:
                instruction, condition = instruction.split(" if")
                if (
                    (">" in condition and acc <= int(condition.split("> ")[1]))
                    or
                    ("<" in condition and acc >= int(condition.split("< ")[1]))
                ):
                    continue
            if "+" in instruction:
                acc += int(instruction.split(" + ")[1])
            elif "-" in instruction:
                acc = int(instruction.split(" - ")[0]) - acc
    return acc


def part_2():
    ranges = [(2026, 2026)]
    with open("day_11.txt") as file:
        for line in file.read().splitlines()[::-1]:
            instruction = line.split("acc = ")[1]
            if "if" in instruction:
                instruction, condition = instruction.split(" if")
            else:
                condition = None

            candidates = []
            for start, end in ranges:
                if "+" in instruction:
                    new_start = start - int(instruction.split(" + ")[1])
                    new_end = end - int(instruction.split(" + ")[1])
                elif "-" in instruction:
                    new_start = int(instruction.split(" - ")[0]) - start
                    new_end = int(instruction.split(" - ")[0]) - end
                new_start, new_end = min(new_start, new_end), max(new_start, new_end)

                if not condition:
                    candidates.append((new_start, new_end))
                elif ">" in condition:
                    threshold = int(condition.split("> ")[1])
                    candidates.append((max(new_start, threshold + 1), new_end))
                    candidates.append((start, min(end, threshold)))
                elif "<" in condition:
                    threshold = int(condition.split("< ")[1])
                    candidates.append((new_start, min(new_end, threshold - 1)))
                    candidates.append((max(start, threshold), end))

            candidates = sorted(candidates)
            new_ranges = []
            for start, end in candidates:
                if start > end:
                    continue
                if new_ranges and start <= (end_ := new_ranges[-1][1]) + 1 and end >= (start_ := new_ranges[-1][0]) - 1:
                    new_ranges[-1] = (min(start, start_), max(end, end_))
                else:
                    new_ranges.append((start, end))
            ranges = new_ranges
        return sum(end - start + 1 for start, end in ranges)



print(f"Part 1: {part_1()}")
print(f"Part 2: {part_2()}")