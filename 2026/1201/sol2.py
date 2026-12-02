from aocd import data, submit
from collections import defaultdict
import heapq

ids = data.splitlines()

# part 2 solution
ans = 1
m = defaultdict(int)
for id in ids:
    m[int(id)] += 1
pq = []
for key, val in m.items():
    heapq.heappush(pq, (val, key))
for i in range(3):
    freq, num = heapq.heappop(pq)
    ans *= num

submit(ans)
