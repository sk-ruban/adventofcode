from collections import Counter
from math import prod

file = [int(x) for x in open('input')]
common = Counter(file).most_common()

part1 = prod(n for n, _ in common[:3])
part2 = prod(n for n, _ in common[-3:])

print(part1, part2)
