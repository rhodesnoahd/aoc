import os
import time

d = {}  # devices
script_dir = os.path.dirname(os.path.abspath(__file__))
input_file_path = os.path.join(script_dir, "input.txt")
with open(input_file_path, "r") as file:
    for line in file:
        word = line.strip().split(" ")
        key = word[0][: len(word[0]) - 1]
        d[key] = tuple(word[1:])


# part 1 solution
def dfs(path, mem):
    if path[-1] in mem:
        return mem[path[-1]]

    if path[-1] == "out":
        return 1

    if path[-1] in d:
        for device in d[path[-1]]:
            path.append(device)
            tmp = dfs(path, mem)
            path.pop()
            if path[-1] in mem:
                mem[path[-1]] += tmp
            else:
                mem[path[-1]] = tmp
        return mem[path[-1]]


start_time = time.perf_counter()

ans = dfs(["you"], {})

print(ans)

end_time = time.perf_counter()
elapsed_time = end_time - start_time
print(f"execution time: {elapsed_time:.4f} seconds")
