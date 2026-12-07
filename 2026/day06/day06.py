from collections import defaultdict

instructions = {
    int(k) : [int(x) for x in v.split(',')]
    for k, v in (line.split('-') for line in open('input').read().splitlines())
}

graph = defaultdict(set)
for k, v in instructions.items():
    for i in v:
        graph[k].add(i)
        graph[i].add(k)

def furthest(i):
    seen = {i}
    curr = [i]
    steps = 0

    while curr:
        nxt = []
        for c in curr:
            for d in graph[c]:
                if d not in seen:
                    seen.add(d)
                    nxt.append(d)
        if nxt:
            steps += 1
        curr = nxt

    return steps

part1 = min(graph, key=furthest)
print(part1)
