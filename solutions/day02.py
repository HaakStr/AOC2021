with open("puzzles/puzzle02.txt", encoding="utf8") as f:
    commands = [(cmd, int(x)) for cmd, x in (line.split() for line in f)]


depth_part_1 = depth_part_2 = horizontal = aim = 0

for command, quantity in commands:
    match command:
        case "forward":
            horizontal += quantity
            depth_part_2 += aim * quantity
        case "down":
            depth_part_1 += quantity
            aim += quantity
        case "up":
            depth_part_1 -= quantity
            aim -= quantity

print(f"Part 1: {depth_part_1 * horizontal}")
print(f"Part 2: {depth_part_2 * horizontal}")
