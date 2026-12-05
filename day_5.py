import itertools


def press_button(operation, number):
    match operation:
        case _ if operation.isdigit():
            return operation if number == "0" else number + operation
        case _ if "*" in operation:
            return str(int(number) * int(operation.split("*")[1]))
        case _ if "/" in operation:
            return str(int(number) // int(operation.split("/")[1]))
        case _ if "->" in operation:
            old, new = operation.split("->")
            return number.replace(old, new)
        case "oct":
            return oct(int(number))[2:]
        case "bksp":
            return number[:-1] or "0"


with open("day_5.txt") as file:
    operations = [operation for operation in file.readline().strip("[]\n").split("] [")]

numbers = {"0"}
last = {"0"}
for button_presses in itertools.count(1):
    current = set()
    for number in last:
        for operation in operations:
            new_number = press_button(operation, number)
            if len(new_number) <= 4 and new_number not in numbers:
                current.add(new_number)
    if not current:
        break
    numbers.update(current)
    if button_presses == 3:
        print(f"Part 1: {sum(int(number) for number in numbers)}")
    last = current

print(f"Part 2: {sum(int(number) for number in numbers)}")

