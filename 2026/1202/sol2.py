from aocd import get_data, submit
from collections import defaultdict

program = get_data(day=2, year=2026)

# part 2 solution
ans = 0
l = ['r', 'o', 'y', 'g', 'b', 'v']
freq = {}
for c in program:
    freq[c] = freq.get(c, 0) + 1
prev = 0 # start on 'r'
used = [False] * 6
_program = ""
for key in freq:
    next = None
    for j in range(6):
        next = (prev - j) % 6
        if not used[next] and l[next] in freq:
            break
    _program += l[next] * freq[l[next]]
    used[next] = True
    prev = next
m = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
prev = 0
for c in _program:
    next = m[c]
    ans += next - prev if prev < next else 6 - (prev - next)
    prev = next

print(ans)
submit(ans, part="b", day=2, year=2026)