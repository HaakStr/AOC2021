with open("puzzles/puzzle01.txt", "r", encoding="utf8") as file:
    lines = file.readlines()
    lines = [int(line.strip()) for line in lines]


def number_of_increases(data: list[int], window_size: int) -> int:
    return sum(data[i] > data[i - window_size] for i in range(window_size, len(data)))


print(f"Part 1: {number_of_increases(lines, window_size=1)}")
print(f"Part 2: {number_of_increases(lines, window_size=3)}")
