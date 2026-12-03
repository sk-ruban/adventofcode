from itertools import permutations


forest = open('input').read().strip().split("\n")
trees = {(x, y) for y, lines in enumerate(forest) for x, _ in enumerate(lines) if forest[y][x] == '#'}
part1, part2 = 0, 0

for x, y in trees:
    for d in range(1, len(forest[0]) - x):
        if (x + d, y) in trees and (x, y + d) in trees and (x + d, y + d) in trees:
            part1 += 1

for (x1, y1), (x2, y2) in permutations(trees, 2):
    dx, dy = x2 - x1, y2 - y1
    if (x1 - dy, y1 + dx) in trees and (x2 - dy, y2 + dx) in trees:
        part2 += 1

print(part1, part2 // 4)
