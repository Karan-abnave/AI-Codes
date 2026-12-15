# Tower of Hanoi using State Space Search

from collections import deque

def solve_hanoi(n):

    start = (tuple(range(n, 0, -1)), (), ())
    goal = ((), (), tuple(range(n, 0, -1)))

    queue = deque([start])
    parent = {start: None}

    while queue:

        state = queue.popleft()

        if state == goal:
            path = []

            while state is not None:
                path.append(state)
                state = parent[state]

            return path[::-1]

        for i in range(3):
            if not state[i]:
                continue

            for j in range(3):
                if i == j:
                    continue

                new_state = [list(rod) for rod in state]

                disk = new_state[i][-1]

                if not new_state[j] or disk < new_state[j][-1]:

                    new_state[i].pop()
                    new_state[j].append(disk)

                    new_state = tuple(
                        tuple(rod) for rod in new_state
                    )

                    if new_state not in parent:
                        parent[new_state] = state
                        queue.append(new_state)

    return None


n = 3
path = solve_hanoi(n)

if path:
    print("Tower of Hanoi Solution:")

    for step, state in enumerate(path):
        print("\nStep:", step)
        print("A:", state[0])
        print("B:", state[1])
        print("C:", state[2])

    print("\nTotal Moves:", len(path) - 1)