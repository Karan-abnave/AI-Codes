from collections import deque

# Grid Input
grid = [input("Enter row: ").upper() for i in range(5)]

# Find Start and Goal
for i in range(5):
    for j in range(5):
        if grid[i][j] == 'S':
            start = (i, j)
        if grid[i][j] == 'G':
            goal = (i, j)

# Manhattan Distance
def heuristic(p):
    return abs(p[0]-goal[0]) + abs(p[1]-goal[1])

# BFS
queue = deque([start])
parent = {start: None}
obstacles = set()

while queue:
    r, c = queue.popleft()

    if (r, c) == goal:
        break

    neighbours = [(r,c+1), (r+1,c), (r,c-1), (r-1,c)]
    neighbours.sort(key=heuristic)

    for nr, nc in neighbours:
        pos = (nr, nc)

        if 0 <= nr < 5 and 0 <= nc < 5:
            if grid[nr][nc] == '#':
                obstacles.add(pos)
            elif pos not in parent:
                parent[pos] = (r, c)
                queue.append(pos)

# Display Path
if goal in parent:
    path = []
    p = goal

    while p is not None:
        path.append(p)
        p = parent[p]

    print("Goal Reached!")
    print("Final Path:", path[::-1])
else:
    print("Goal Cannot Be Reached!")

print("Visited Cells:", list(parent))
print("Obstacles:", obstacles)