import day02_part1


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


if __name__ == "__main__":
    with open('sample.txt') as f:
        l = f.readline().strip()

    program_as_numbers = [day02_part1.color_to_number[i] for i in l]

    # Create histogram of all numbers, aka 'targets' in 'program'
    target_hist = create_histogram(program_as_numbers)

    current_pos = 1
    result = []

    while len(target_hist):
        # Find target with largest possible distance
        targets_with_distance =[(i, day02_part1.get_distance(i, current_pos)) for i in target_hist]
        target_with_largest_distance = sorted(targets_with_distance, key=lambda t: t[1])[-1]
        target = target_with_largest_distance[0]

        # Remove the candidate we've just used
        target_hist[target] -= 1
        if target_hist[target] == 0:
            target_hist.pop(target)

        current_pos = target
        result.append(number_to_color[current_pos])

    day02_part1.part1(result)
