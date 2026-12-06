from itertools import product
import re

ops = open('input').read().strip().split(" ")
seen1, seen2 = set(), set()

def press(num, p):
    if p[1] == '*': return num * int(p[2:-1])
    if p[1] == '/': return num // int(p[2:-1])
    if p == "[oct]": return int(format(num, 'o'))
    if p == "[bksp]": return num // 10
    if m := re.fullmatch(r'\[(\d+)->(\d+)\]', p):
        a, b = m.groups()
        return int(str(num).replace(a, b))

    return int(str(num) + p.strip("[]"))

for i in range(4):
    for presses in product(ops, repeat=3):
        num = 0
        for p in presses:
            num = press(num, p)
        seen1.add(num)

start = [0]
while start:
    nxt = []
    for n in start:
        for p in ops:
            new = press(n, p)
            if new not in seen2 and new <= 9999:
                nxt.append(press(n, p))
                seen2.add(new)
    start = nxt

part1 = sum(seen1)
part2 = sum(seen2)
print(part1, part2)
