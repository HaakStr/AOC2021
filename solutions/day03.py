with open("puzzles/puzzle03.txt", encoding="utf8") as file:
    lines = [line.strip() for line in file.readlines()]


def part1(data: list[str]) -> int:
    counter = [0] * len(data[0])

    for line in data:
        for i, digit in enumerate(line):
            if digit == "0":
                counter[i] -= 1
            else:
                counter[i] += 1

    gamma_rate = str()
    epsilon_rate = str()

    for count in counter:
        if count < 0:
            gamma_rate += "0"
            epsilon_rate += "1"
        else:
            gamma_rate += "1"
            epsilon_rate += "0"

    return int(gamma_rate, 2) * int(epsilon_rate, 2)


def part2(data: list[str]) -> None:

    pass


print(part1(lines))
print(part2(lines))
