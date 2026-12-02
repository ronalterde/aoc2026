color_to_number = {
    'r' : 1,
    'o' : 2,
    'y' : 3,
    'g' : 4,
    'b' : 5,
    'v' : 6
}

number_to_color = {
      1:'r',
      2:'o',
      3:'y',
      4:'g',
      5:'b',
      6:'v' 
}

def create_histogram(numbers):
    hist = dict()
    for i in numbers:
      if i in hist:
        hist[i] += 1
      else:
        hist[i] = 1
    return hist


def get_distance(target, current_pos):
    dist = target - current_pos
    if dist <= 0:
        dist += 6
    return dist


f = open('input.txt')
l = f.readline()
l = l.strip()
ll = [color_to_number[i] for i in l]
h = create_histogram(ll)
current_pos = 1

while len(h):
    hh =[(i, get_distance(i, current_pos)) for i in h]
    hhh = sorted(hh, key=lambda t: t[1])[-1]
    target = hhh[0]
    dist = hhh[1]

    # Decrement count in histogram
    h[target] -= 1
    if h[target] == 0:
        h.pop(target)

    current_pos = target

    print(number_to_color[current_pos], end='')


with open('input2.txt') as f:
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

