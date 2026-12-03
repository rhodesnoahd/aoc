from aocd import get_data, submit

program = get_data(day=2, year=2026)

# part 1 solution
ans = 0
m = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
prev = 0
for c in program:
    ans += m[c] - prev if prev < m[c] else 6 - (prev - m[c])
    prev = m[c]

print(ans)
submit(ans, part="a", day=2, year=2026)