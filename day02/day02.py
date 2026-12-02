color_to_number = {
    'r' : 1,
    'o' : 2,
    'y' : 3,
    'g' : 4,
    'b' : 5,
    'v' : 6
}

with open('sample.txt') as f:
    total_distance = 0
    current_pos = 1

    print(f"target\tdelta\ttotal_distance")

    while True:
        c = f.read(1)
        if c == '' or c == '\n':
            break
        target_waypoint = color_to_number[c]
        delta = target_waypoint - current_pos
        if delta <= 0:
            delta += 6
        total_distance += delta
        current_pos = target_waypoint
        print(f"{target_waypoint}\t{delta}\t{total_distance}")

