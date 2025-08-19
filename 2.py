grid = [
    "####",
    "#S #",
    "# T#",
    "#T #",
    "####"
]

start = None
tasks = []

for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] == "S": start = (r, c)
        if grid[r][c] == "T": tasks.append((r, c))

print("start position",start)
print("tasks cells",tasks)
