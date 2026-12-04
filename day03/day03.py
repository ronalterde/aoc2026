import numpy as np

coords = []

with open("sample.txt") as f:
    for i, line in enumerate(f.readlines()):
        line = line.strip()
        width = len(line)

        for k, x in enumerate(line):
            if x == '#':
                coords.append([k, i])

trees = np.array(coords)


def corners(c, dist):
    return np.array([c + [0, dist], c + [dist, 0], c + [dist, dist]])


def all_corners_are_trees(co):
    return (np.any([np.array_equal(i, co[0]) for i in trees]) and np.any([np.array_equal(i, co[1]) for i in trees]) and np.any([np.array_equal(i, co[2]) for i in trees]))

count = 0

for idx, tree in enumerate(trees):
    # Skip trees at bottom and right
    if tree[0] == width-1 or tree[1] == width-1:
        continue

    for dist in range(1, width-tree[0]):
        if all_corners_are_trees(corners(tree, dist)):
            count += 1

    print(idx, count)

