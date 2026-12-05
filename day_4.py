import itertools
import re


def get_pattern_length(barcode):
    for len_pattern in range(1, len(barcode) + 1):
        if all(len(set(barcode[start::len_pattern]) - {"?"}) <= 1 for start in range(len_pattern)):
            return len_pattern


with open("day_4.txt") as file:
    barcodes = file.read().splitlines()

print(f"Part 1: {sum(get_pattern_length(barcode) for barcode in barcodes)}")

print(f"Part 2: {get_pattern_length("".join(barcodes))}")

