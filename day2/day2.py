import os

instructions_list = []


def load_numbers(filename):
    if os.path.isfile(filename):
        with open(filename) as file:
            return file.readline()
    else:
        return "File has not been found"
    

data = load_numbers("input.txt")
ranges = data.split(',')


def part1():
    count = 0
    for number_range in ranges:
        first, last = number_range.split('-')
        for number in range(int(first), int(last) + 1):
            digits = str(number)
            length_digits = len(digits)
            half = int(length_digits / 2)
            first_half = digits[:half]
            second_half = digits[half:]
            if first_half == second_half:
                count += number
    return count


def part2():
    count = 0
    for number_range in ranges:
        first, last = number_range.split('-')
        for number in range(int(first), int(last) + 1):
            digits = str(number)
            length_digits = len(digits)
            for pattern_length in range(1, int(length_digits / 2) + 1):
                is_invalid = True
                if length_digits % pattern_length != 0:
                    continue
                pattern = digits[:pattern_length]
                for i in range(pattern_length, len(digits), pattern_length):
                    second_pattern = digits[i:]
                    if second_pattern.startswith(pattern):
                        continue
                    is_invalid = False
                    break
                if is_invalid:
                    count += number
                    print(number)
                    break
    return count


print(part2())
