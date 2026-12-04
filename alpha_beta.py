import math

pruned = []

def alphabeta(node, depth, alpha, beta, maximizing):

    if depth == 0 or not isinstance(node, list):
        return node

    if maximizing:
        best = -float('inf')

        for i, child in enumerate(node):
            value = alphabeta(child, depth-1, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                pruned.extend(node[i+1:])
                break

        return best

    else:
        best = float('inf')

        for i, child in enumerate(node):
            value = alphabeta(child, depth-1, alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                pruned.extend(node[i+1:])
                break

        return best


try:
    tree = list(map(int, input("Enter leaf nodes: ").split()))

    if len(tree) == 0 or (len(tree) & (len(tree)-1)) != 0:
        raise ValueError("Invalid input")

    depth = int(math.log2(len(tree)))

    while len(tree) > 2:
        tree = [tree[i:i+2] for i in range(0, len(tree), 2)]

    result = alphabeta(tree, depth, -math.inf, math.inf, True)

    print("Optimal value:", result)
    print("Pruned nodes:", pruned)

except Exception as e:
    print("Error:", e)
