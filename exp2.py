import heapq

start=(1,2,3,4,0,6,7,5,8)
goal=(1,2,3,4,5,6,7,8,0)

def h(s):
    return sum(abs(i//3-(x-1)//3)+abs(i%3-(x-1)%3)
               for i,x in enumerate(s) if x)

def astar(start):
    q=[(h(start),0,start)]
    parent = {start:None}
    cost = {start : 0}

    while q:
        f,g,s = heapq.heappop(q)

        if s == goal:
            path = []
            while s is not None:
                path.append(s)
                s=parent[s]
            return path[::-1]

        if g!=cost[s]:
            continue

        z=s.index(0)

        for p in [z-3,z+3,z-1,z+1]:
            if 0 <= p <9 and not (p//3!=z//3 and abs(p-z)==1):
                a=list(s)
                a[z],a[p]=a[p],a[z]
                t=tuple(a)
                ng=g+1

                if t not in cost or ng < cost[t]:
                    cost[t]=ng
                    parent[t]=s
                    heapq.heappush(q,(ng+h(t),ng,t))

    return None

path = astar(start)
if path:
    print("Solution Found!")
    for step,s in enumerate(path):
        print("\nStep:",step)
        for i in range(0,9,3):
            print(s[i:i+3])
    print("\nTotal Moves:",len(path)-1)
else:
    print("No Solution Found")
