from itertools import cycle

input = open('input').read().strip()

def dist(program):
    waypoints = cycle("roygbv")
    next(waypoints)
    total = 0

    for c in program:
        while True:
            total += 1
            if next(waypoints) == c:
                break
    return total

part1 = dist(input)
part2 = dist(sorted(input, key="rvbgyo".index))

print(part1, part2)
