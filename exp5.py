from collections import deque

grid = [
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,1,0],
    [1,1,0,0,0],
    [0,0,0,1,0]
]

start=(0,0)
goal=(4,4)

directions = [
    (-1,0,"UP"),
    (1,0,"DOWN"),
    (0,-1,"LEFT"),
    (0,1,"RIGHT")
]

queue = deque([start])
visited = {start}
parent = {start:None}

while queue:
    current=queue.popleft()

    if current == goal:
        break

    for dr,dc,action in directions:
        r=current[0]+dr
        c=current[1]+dc
        next_pos=(r,c)

        if (0<=r<5 and 0<=c<5
            and grid[r][c]==0
            and next_pos not in visited):

            visited.add(next_pos)
            parent[next_pos]=(current,action)
            queue.append(next_pos)

if goal in parent:
    path=[]
    current=goal

    while current!=start:
        previous,action=parent[current]
        path.append((action,current))
        current=previous
    path.reverse()

    print("Shortest Path Found!")
    print("Start:",start)

    for action,position in path:
        print(action,"->",position)
    print("Goal:",goal)
    print("Total Steps:",len(path))
else:
    print("No Path Found")