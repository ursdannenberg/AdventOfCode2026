with open("day_1.txt") as file:
    ids = tuple(int(id_) for id_ in file.read().splitlines())

id_counts = {id_: ids.count(id_) for id_ in set(ids)}
id_counts_sorted = sorted(id_counts, key=lambda x: id_counts[x], reverse=True)

print(f"Part 1: {id_counts_sorted[0] * id_counts_sorted[1] * id_counts_sorted[2]}")
print(f"Part 2: {id_counts_sorted[-3] * id_counts_sorted[-2] * id_counts_sorted[-1]}")