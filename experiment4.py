from collections import deque

n = int(input("Enter number of disks:"))
start = (0,)*n
goal = (2,)*n

queue = deque([start])
parent = {start:None}
moves = {}

while queue:
    state = queue.popleft()

    if state == goal:
        break

    for i in range(n):
        src = state[i]

        if any(state[j] == src for j in range(i)):
            continue
        for dst in range(3):
            if dst == src or any(state[j] == dst for j in range(i)):
                continue

            new = list(state)
            new[i] = dst
            new = tuple(new)

            if new not in parent:
                parent[new]=state
                moves[new]=(i+1,src,dst)
                queue.append(new)

#Display solution
path = []
s = goal

while s!=start:
    path.append(moves[s])
    s=parent[s]

path.reverse()

print("\nSolution Found!")
print("Initial State:", start)

for disk,src,dst in path:
    print("Move Disk",disk,"from","ABC"[src],"to","ABC"[dst])
print("Goal State:", goal)
print("Total Moves:", len(path))


