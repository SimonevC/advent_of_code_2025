import os

start_number = 50
instructions_list = []


def load_numbers(filename):
    if os.path.isfile(filename):
        with open(filename) as file:
            return file.readlines()
    else:
        return "File has not been found"
    

data = load_numbers("instructions.txt")

for line in data:
    parts = line.strip()
    instructions_list.append(parts)

number = start_number
counter = 0

for instruction in instructions_list:
    if instruction[0] == 'R':
        instructions_count = int(instruction[1:])
        while instructions_count != 0:
            number += 1
            instructions_count -= 1
            while number > 99:
                number -= 100
            if number == 0:
                counter += 1
    if instruction[0] == 'L':
        instructions_count = int(instruction[1:])
        while instructions_count != 0:
            number -= 1
            instructions_count -= 1
            while number < 0:
                number += 100
            if number == 0:
                counter += 1
    # if number == 0:
    #     counter += 1

print(counter)
