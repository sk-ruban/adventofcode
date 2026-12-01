from collections import Counter

file = [int(x) for x in open('input')]
common = Counter(file).most_common()

part1 = common[0][0] * common[1][0] * common[2][0]
part2 = common[-1][0] * common[-2][0] * common[-3][0]

print(part1, part2)
