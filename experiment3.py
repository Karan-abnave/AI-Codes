# Minimax with Alpha-Beta Pruning

nodes = 0

def minimax(node, alpha, beta, maximizing):

    global nodes

    if isinstance(node, int):
        nodes += 1
        return node

    if maximizing:
        best = float('-inf')

        for child in node:
            value = minimax(child, alpha, beta, False)

            best = max(best, value)
            alpha = max(alpha, best)

            if alpha >= beta:
                break

        return best

    else:
        best = float('inf')

        for child in node:
            value = minimax(child, alpha, beta, True)

            best = min(best, value)
            beta = min(beta, best)

            if alpha >= beta:
                break

        return best


# Game Tree
tree = [
    [3, 5],
    [2, 9]
]

best_value = float('-inf')
best_move = None
alpha = float('-inf')
beta = float('inf')

for i, child in enumerate(tree):

    value = minimax(child, alpha, beta, False)

    if value > best_value:
        best_value = value
        best_move = chr(65 + i)

    alpha = max(alpha, best_value)

print("Optimal Move:", best_move)
print("Best Value:", best_value)
print("Nodes Evaluated:", nodes)