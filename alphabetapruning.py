

def alpha_beta(node, alpha, beta, maximizing):

    # Terminal node
    if isinstance(node, int):
        print("Visited leaf:", node)
        return node

    if maximizing:
        value = float('-inf')

        for i, child in enumerate(node):

            value = max(value, alpha_beta(
                child, alpha, beta, False))

            alpha = max(alpha, value)

            print("MAX: Alpha =", alpha,
                  "Beta =", beta)

            if alpha >= beta:
                if node[i+1:]:
                    print("Pruned:", node[i+1:])
                break

        return value

    else:
        value = float('inf')

        for i, child in enumerate(node):

            value = min(value, alpha_beta(
                child, alpha, beta, True))

            beta = min(beta, value)

            print("MIN: Alpha =", alpha,
                  "Beta =", beta)

            if alpha >= beta:
                if node[i+1:]:
                    print("Pruned:", node[i+1:])
                break

        return value


# Input leaf values
values = list(map(int, input(
    "Enter 8 leaf values: ").split()))

if len(values) != 8:
    print("Please enter exactly 8 values.")

else:
    # Construct the game tree
    tree = [
        [values[0:2], values[2:4]],
        [values[4:6], values[6:8]]
    ]

    print("\nGame Tree:", tree)
    print("\nAlpha-Beta Pruning:\n")

    result = alpha_beta(
        tree, float('-inf'), float('inf'), True
    )

    print("\nFinal MAX Node Value:", result)
     
