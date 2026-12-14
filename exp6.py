capacity1=4
capacity2=3
start=(0,0)

def get_next_state(state):
    x,y=state
    return[
        (capacity1,y),
        (x,capacity2),
        (0,y),
        (x,0),
        (x-min(x,capacity2-y),
         y+min(x,capacity2-y)),
         (x+min(y,capacity1-x),
          y-min(y,capacity1-x))
    ]

def dfs():
    stack=[(start,[start])]
    visited=set()

    while stack:
        state,path=stack.pop()

        if state in visited:
            continue

        visited.add(state)

        if state[0]==2:
            return path

        for next_state in get_next_state(state):
            if next_state not in visited:
                stack.append(
                    (next_state,path+[next_state])
                )
                
    return None

result=dfs()

if result:
    print("Solution Found!")

    for state in result:
        print(state)

    print("Goal: 2 litres in the 4-litre jug")
    
else:
    print("Solution Not Found")