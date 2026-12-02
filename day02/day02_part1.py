color_to_number = {
    'r' : 1,
    'o' : 2,
    'y' : 3,
    'g' : 4,
    'b' : 5,
    'v' : 6
}


def get_distance(target, current_pos):
    dist = target - current_pos
    if dist <= 0:
        dist += 6
    return dist


def part1(line):
    total_distance = 0
    current_pos = 1

    print(f"target\tdelta\ttotal_distance")

    for c in line:
        target_waypoint = color_to_number[c]
        delta = target_waypoint - current_pos
        if delta <= 0:
            delta += 6
        total_distance += delta
        current_pos = target_waypoint
        print(f"{target_waypoint}\t{delta}\t{total_distance}")


if __name__ == "__main__":
    with open('sample.txt') as f:
        line = f.readline().strip()
        part1(line)
